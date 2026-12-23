"""PONTE Arquivos V1 - receiver. Explicit LAN only; no install, discovery or firewall changes."""
import base64
import hashlib
import hmac
import ipaddress
import json
import os
import re
import secrets
import shutil
import socket
import ssl
import stat
import tempfile
import threading
import time
import unicodedata
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from journal import Journal,ident

SCHEMA="ponte.files.v1"
MAX_FILE=4*1024**3
RESERVE=512*1024**2
CHUNK=256*1024
TTL_CODE=300
TTL_TOKEN=12*3600
RE_HEX=re.compile(r"^[0-9a-f]{64}$")
RE_B64=re.compile(r"^[A-Za-z0-9_-]+$")
RE_DIGITS=re.compile(r"^(0|[1-9][0-9]*)$")
DEVICES={"CON","PRN","AUX","NUL","CONIN$","CONOUT$"}|{f"{a}{n}" for a in ("COM","LPT") for n in ("1","2","3","4","5","6","7","8","9","¹","²","³")}

class ApiError(Exception):
    def __init__(self,status,code):self.status=status;self.code=code;super().__init__(code)

def fail(status,code):raise ApiError(status,code)

def valid_bind(ip):
    try:a=ipaddress.IPv4Address(ip)
    except ValueError:raise ValueError("Escolha IPv4 LAN explícito.")
    if not (a.is_loopback or any(a in ipaddress.IPv4Network(n) for n in ("10.0.0.0/8","172.16.0.0/12","192.168.0.0/16"))):
        raise ValueError("Somente IPv4 local privado ou loopback; sem 0.0.0.0.")
    return str(a)

def decode_name(encoded):
    if not isinstance(encoded,str) or len(encoded)>1024 or not RE_B64.fullmatch(encoded):fail(400,"invalid_name")
    try:
        b=base64.urlsafe_b64decode(encoded+"="*(-len(encoded)%4))
        if base64.urlsafe_b64encode(b).decode().rstrip("=")!=encoded:fail(400,"invalid_name")
        name=b.decode("utf-8")
    except (ValueError,UnicodeError):fail(400,"invalid_name")
    if not name or len(name.encode("utf-16-le"))//2>200 or name.startswith(".") or name.endswith((" ",".")) or any(c in '<>:"/\\|?*' or unicodedata.category(c).startswith("C") for c in name):fail(400,"invalid_name")
    if name.split(".")[0].rstrip(" ").upper() in DEVICES:fail(400,"reserved_name")
    return name

def valid_id(value):
    try:u=uuid.UUID(value)
    except (ValueError,AttributeError):fail(400,"invalid_id")
    if u.version!=4 or str(u)!=value:fail(400,"invalid_id")
    return value

def sha_file(path):
    h=hashlib.sha256();n=0
    with open(path,"rb") as stream:
        while b:=stream.read(CHUNK):h.update(b);n+=len(b)
    return n,h.hexdigest()

def no_reparse(p):
    st=os.lstat(p)
    if stat.S_ISLNK(st.st_mode) or getattr(st,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",0x400):raise ValueError("Reparse/symlink proibido.")
    return st

def directory_identity(path):
    p=Path(os.path.abspath(path))
    if not p.is_absolute() or str(p).startswith("\\\\"):raise ValueError("Escolha pasta local.")
    st=None
    for parent in (*reversed(p.parents),p):
        st=no_reparse(parent)
        if not stat.S_ISDIR(st.st_mode):raise ValueError("Destino precisa ser pasta existente.")
    return (st.st_dev,st.st_ino)

def commit_no_overwrite(src,dst):
    if os.name=="nt":
        import ctypes
        from ctypes import wintypes
        k=ctypes.WinDLL("kernel32",use_last_error=True)
        move=k.MoveFileExW;move.argtypes=(wintypes.LPCWSTR,wintypes.LPCWSTR,wintypes.DWORD);move.restype=wintypes.BOOL
        if not move(str(src),str(dst),8): # MOVEFILE_WRITE_THROUGH, no REPLACE_EXISTING, no COPY_ALLOWED.
            error=ctypes.get_last_error()
            if error in (80,183):raise FileExistsError(str(dst))
            raise OSError(error,"atomic move refused")
    else:
        os.link(src,dst,follow_symlinks=False);os.unlink(src)
        try:
            fd=os.open(str(dst.parent),os.O_RDONLY|os.O_DIRECTORY)
            try:os.fsync(fd)
            finally:os.close(fd)
        except OSError:pass

def cert_context(ip,temp_parent):
    # cryptography official X.509 API. Key file only during SSLContext load.
    from cryptography import x509
    from cryptography.x509.oid import NameOID
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.hazmat.primitives import hashes,serialization
    ip=valid_bind(ip);now=datetime.now(timezone.utc)
    key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,"PONTE Arquivos local")])
    cert=(x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number())
      .not_valid_before(now-timedelta(minutes=3)).not_valid_after(now+timedelta(days=7))
      .add_extension(x509.SubjectAlternativeName([x509.IPAddress(ipaddress.ip_address(ip))]),critical=False)
      .add_extension(x509.BasicConstraints(ca=False,path_length=None),critical=True)
      .add_extension(x509.ExtendedKeyUsage([x509.oid.ExtendedKeyUsageOID.SERVER_AUTH]),critical=False)
      .sign(key,hashes.SHA256()))
    ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);ctx.minimum_version=ssl.TLSVersion.TLSv1_2
    ctx.options|=ssl.OP_NO_COMPRESSION
    with tempfile.TemporaryDirectory(prefix=".ponte-cert-",dir=temp_parent) as folder:
        c=Path(folder)/"cert.pem";k=Path(folder)/"key.pem"
        for dest,data in ((c,cert.public_bytes(serialization.Encoding.PEM)),(k,key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))):
            fd=os.open(dest,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
            with os.fdopen(fd,"wb") as f:f.write(data)
        ctx.load_cert_chain(str(c),str(k))
    return ctx,cert.fingerprint(hashes.SHA256()).hex()

class Receiver:
    def __init__(self,destination,limit=MAX_FILE,progress=None,clock=time.monotonic):
        self.dest=Path(os.path.abspath(destination));self.didentity=directory_identity(self.dest)
        if not 0<=limit<=64*1024**3:raise ValueError("Limite de tamanho inválido.")
        self.limit=limit;self.clock=clock;self.progress=progress or (lambda *x:None)
        self.lock=threading.RLock();self.stop=threading.Event();self.token_hash=None;self.expires=0
        self.code=None;self.code_expires=0;self.attempts=0;self.pending={};self.reserve_pending=0
        self.last_seen=None;self.peer_internet=None;self.internet=None # sinais mostrados nas duas telas
        self.journal=Journal(self.dest,self.check_dest,no_reparse,directory_identity,decode_name,valid_id,sha_file)
        try:self.committed=self.journal.recover()
        except Exception:self.journal.close();raise
    def new_code(self):
        with self.lock:
            self.code=f"{secrets.randbelow(100000000):08d}";self.code_expires=self.clock()+TTL_CODE;self.attempts=0
            return self.code
    def disconnect(self):
        with self.lock:
            self.token_hash=None;self.expires=0;self.code=None;self.last_seen=None;self.peer_internet=None
    def pair(self,code):
        with self.lock:
            if self.stop.is_set() or self.code is None or self.clock()>=self.code_expires or self.attempts>=5:fail(401,"pairing_unavailable")
            self.attempts+=1
            if not isinstance(code,str) or len(code)!=8 or not code.isascii() or not code.isdigit() or not hmac.compare_digest(code,self.code):
                if self.attempts>=5:self.code=None
                fail(401,"invalid_code")
            token=secrets.token_urlsafe(32);self.token_hash=hashlib.sha256(token.encode()).digest();self.expires=self.clock()+TTL_TOKEN;self.code=None;self.last_seen=self.clock();self.peer_internet=None
            return token
    def auth(self,token):
        if not isinstance(token,str) or len(token)>128:fail(401,"unauthorized")
        digest=hashlib.sha256(token.encode()).digest()
        with self.lock:
            if self.stop.is_set() or self.token_hash is None or self.clock()>=self.expires or not hmac.compare_digest(self.token_hash,digest):fail(401,"unauthorized")
            self.last_seen=self.clock()
        return digest.hex()
    def check_dest(self):
        try:
            if directory_identity(self.dest)!=self.didentity:fail(503,"destination_changed")
        except (OSError,ValueError):fail(503,"destination_unavailable")
    def sign(self,token,entry):
        canonical="\n".join([entry["id"],entry["name_b64"],str(entry["size"]),entry["sha256"],"committed"]).encode("ascii")
        return {"schema":SCHEMA,"id":entry["id"],"name":entry["name"],"size":entry["size"],"sha256":entry["sha256"],"status":"committed","receipt":hmac.new(token.encode(),canonical,hashlib.sha256).hexdigest()}
    def verify_committed(self,entry):
        self.check_dest();p=self.dest/entry["name"]
        try:
            st=no_reparse(p)
            if not stat.S_ISREG(st.st_mode) or st.st_size!=entry["size"]:fail(409,"committed_file_changed")
            n,digest=sha_file(p)
            if n!=entry["size"] or digest!=entry["sha256"]:fail(409,"committed_file_changed")
        except (OSError,ValueError):fail(409,"committed_file_changed")
    def receipt(self,token,id):
        owner=self.auth(token);valid_id(id)
        with self.lock:
            entry=self.committed.get(id)
            if not entry:fail(404,"not_committed")
        self.verify_committed(entry);self.auth(token)
        return self.sign(token,entry)
    def upload(self,token,id,name_b64,size,sha,stream):
        owner=self.auth(token);valid_id(id);name=decode_name(name_b64)
        if type(size)is not int or size<0:fail(400,"invalid_size")
        if size>self.limit:fail(413,"size_limit")
        if not isinstance(sha,str) or not RE_HEX.fullmatch(sha):fail(400,"invalid_sha256")
        entry=dict(id=id,name=name,name_b64=name_b64,size=size,sha256=sha)
        target=self.dest/name
        with self.lock:
            self.check_dest()
            old=self.committed.get(id)
            if old:
                if any(old[k]!=entry[k] for k in ("id","name","name_b64","size","sha256")):fail(409,"id_conflict")
                retry=True
            else:
                retry=False
                if id in self.pending:fail(409,"in_progress")
                if any(p["name"].casefold()==name.casefold() for p in self.pending.values()):fail(409,"name_conflict")
                if os.path.lexists(target):fail(409,"name_conflict")
                if shutil.disk_usage(self.dest).free-self.reserve_pending-size<RESERVE:fail(503,"insufficient_space")
                self.pending[id]=entry;self.reserve_pending+=size
        # Retry must consume and verify exact upload (not commit a second file).
        if retry:
            hash_=hashlib.sha256();left=size
            while left:
                self.auth(token)
                b=stream.read(min(CHUNK,left))
                if not b:fail(400,"transfer_incomplete")
                left-=len(b);hash_.update(b)
            if not hmac.compare_digest(hash_.hexdigest(),sha):fail(422,"sha256_mismatch")
            self.verify_committed(old);self.auth(token);return 200,self.sign(token,old)
        tmp=None;fd=None;registered=False;moved=False
        try:
            self.check_dest();fd,path=tempfile.mkstemp(prefix=".ponte-stage-",suffix=".part",dir=self.dest);tmp=Path(path)
            stage_id=ident(os.fstat(fd));stage_name=tmp.name
            self.journal.write("receiving",entry,stage_name,stage_id);registered=True
            self.progress("start",id,name,0,size)
            h=hashlib.sha256();left=size
            with os.fdopen(fd,"wb") as f:
                fd=None
                while left:
                    self.auth(token)
                    b=stream.read(min(CHUNK,left))
                    if not b:fail(400,"transfer_incomplete")
                    f.write(b);h.update(b);left-=len(b)
                    self.progress("progress",id,name,size-left,size)
                f.flush();os.fsync(f.fileno())
            if not hmac.compare_digest(h.hexdigest(),sha):fail(422,"sha256_mismatch")
            with self.lock:
                self.auth(token);self.check_dest()
                if ident(no_reparse(tmp))!=stage_id:fail(503,"staging_changed")
                self.journal.write("ready",entry,stage_name,stage_id)
                if os.path.lexists(target):fail(409,"name_conflict")
                try:commit_no_overwrite(tmp,target)
                except FileExistsError:fail(409,"name_conflict")
                tmp=None;moved=True
                self.journal.write("committed",entry,stage_name,stage_id)
                self.committed[id]=entry
            self.progress("done",id,name,size,size)
            return 201,self.sign(token,entry)
        except ApiError:
            self.progress("failed",id,name,0,size);raise
        except (OSError,ValueError):
            self.progress("failed",id,name,0,size);fail(503,"storage_or_stream_error")
        finally:
            if fd is not None:os.close(fd)
            if tmp is not None:
                try:
                    self.check_dest();no_reparse(tmp);tmp.unlink()
                except (OSError,ValueError,ApiError):pass
            if registered and not moved:
                try:self.journal.remove(id)
                except (OSError,ValueError,ApiError):pass
            with self.lock:self.pending.pop(id,None);self.reserve_pending-=size

class Handler(BaseHTTPRequestHandler):
    protocol_version="HTTP/1.0"
    server_version="PONTE";sys_version=""
    def log_message(self,*args):pass
    def send_json(self,status,body):
        data=json.dumps(body,ensure_ascii=False,separators=(",",":")).encode("utf-8")
        self.send_response(status);self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Cache-Control","no-store");self.send_header("Connection","close");self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data)
        self.close_connection=True
    def header(self,k,required=True):
        vals=self.headers.get_all(k,[])
        if len(vals)!=1:
            if not required and not vals:return None
            fail(400,"invalid_headers")
        return vals[0]
    def length(self,limit):
        if self.headers.get_all("Transfer-Encoding") or self.headers.get_all("Expect"):fail(400,"invalid_headers")
        v=self.header("Content-Length")
        if len(v)>14 or not RE_DIGITS.fullmatch(v):fail(400,"invalid_size")
        n=int(v)
        if n>limit:fail(413,"size_limit")
        return n
    def token(self):
        v=self.header("Authorization",False)
        if not v or not v.startswith("Bearer "):fail(401,"unauthorized")
        return v[7:]
    def dispatch(self):
        r=self.server.receiver
        if "?" in self.path or "#" in self.path:fail(404,"not_found")
        if self.command=="GET" and self.path=="/v1/health":return 200,{"schema":SCHEMA,"status":"ready"}
        if self.command=="POST" and self.path=="/v1/pair":
            if self.header("Content-Type").split(";")[0].strip().lower()!="application/json":fail(400,"invalid_content_type")
            n=self.length(128)
            try:d=json.loads(self.rfile.read(n))
            except (ValueError,UnicodeError):fail(400,"invalid_json")
            if not isinstance(d,dict) or set(d)!={"code"}:fail(400,"invalid_pair_request")
            return 200,{"schema":SCHEMA,"token":r.pair(d["code"]),"expires_in":TTL_TOKEN}
        if self.command=="GET" and self.path=="/v1/ping":
            r.auth(self.token());net=self.header("X-Internet",False)
            if net not in (None,"0","1"):fail(400,"invalid_headers")
            r.peer_internet=None if net is None else net=="1"
            return 200,{"schema":SCHEMA,"status":"linked","internet":r.internet}
        if self.path.startswith("/v1/files/"):
            token=self.token();r.auth(token);i=self.path[len("/v1/files/"):]
            if self.command=="GET":return 200,r.receipt(token,i)
            if self.command=="PUT":
                if self.header("Content-Type").lower()!="application/octet-stream":fail(400,"invalid_content_type")
                n=self.length(r.limit);extra=self.header("X-File-Size",False)
                if extra is not None and extra!=str(n):fail(400,"invalid_size")
                return r.upload(token,i,self.header("X-File-Name-B64"),n,self.header("X-File-SHA256"),self.rfile)
        fail(404,"not_found")
    def handle_api(self):
        try:
            status,data=self.dispatch();self.send_json(status,data)
        except ApiError as e:
            try:self.send_json(e.status,{"schema":SCHEMA,"error":e.code})
            except OSError:pass
        except (OSError,ValueError):
            try:self.send_json(503,{"schema":SCHEMA,"error":"connection_or_storage_error"})
            except OSError:pass
        finally:self.close_connection=True
    do_GET=do_POST=do_PUT=do_DELETE=do_PATCH=handle_api

class Server(ThreadingHTTPServer):
    daemon_threads=False;allow_reuse_address=False;request_queue_size=8
    def __init__(self,ip,port,receiver,context):
        self.receiver=receiver;self.context=context;self.slots=threading.BoundedSemaphore(4)
        super().__init__((valid_bind(ip),port),Handler)
    def process_request(self,request,client_address):
        if not self.slots.acquire(blocking=False):
            self.shutdown_request(request);return
        try:super().process_request(request,client_address)
        except Exception:self.slots.release();raise
    def process_request_thread(self,request,client_address):
        try:
            request.settimeout(15);secure=self.context.wrap_socket(request,server_side=True)
            try:self.finish_request(secure,client_address)
            finally:self.shutdown_request(secure)
        except (OSError,ssl.SSLError):self.shutdown_request(request)
        finally:self.slots.release()
    def handle_error(self,request,client_address):pass
    def close_receiver(self):
        self.receiver.stop.set();self.receiver.disconnect();self.shutdown();self.server_close();self.receiver.journal.close()

def serve(ip,port,destination,limit=MAX_FILE,progress=None,clock=time.monotonic):
    r=Receiver(destination,limit,progress,clock)
    try:ctx,fp=cert_context(ip,r.dest);s=Server(ip,port,r,ctx)
    except Exception:r.journal.close();raise
    t=threading.Thread(target=s.serve_forever,daemon=True,name="ponte-listener");t.start()
    return s,r,fp,t
