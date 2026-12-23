"""Minimal local receipt journal, no secrets. Only files created by this receiver."""
import json,os,re,stat,tempfile,uuid
from pathlib import Path

def ident(st):return [int(st.st_dev),int(st.st_ino)]

class Journal:
    def __init__(self,dest,check_dest,no_reparse,dir_id,decode_name,valid_id,sha_file):
        self.dest=Path(dest);self.check_dest=check_dest;self.no_reparse=no_reparse;self.dir_id=dir_id
        self.decode_name=decode_name;self.valid_id=valid_id;self.sha_file=sha_file
        self.folder=self.dest/".ponte-receipts"
        self.check_dest()
        try:self.folder.mkdir(mode=0o700)
        except FileExistsError:pass
        self.identity=dir_id(self.folder);self.handle=None
        self.check()
        lock=self.folder/"receiver.lock"
        try:no_reparse(lock)
        except FileNotFoundError:pass
        self.handle=open(lock,"a+b")
        try:
            if ident(os.fstat(self.handle.fileno()))!=ident(no_reparse(lock)):raise ValueError("Journal lock alterado.")
            self.handle.seek(0)
            if os.name=="nt":
                import msvcrt
                if self.handle.read(1)==b"":self.handle.write(b"0");self.handle.flush()
                self.handle.seek(0);msvcrt.locking(self.handle.fileno(),msvcrt.LK_NBLCK,1)
            else:
                import fcntl
                fcntl.flock(self.handle,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except Exception:
            self.handle.close();self.handle=None;raise ValueError("Pasta já recebendo ou journal inseguro.")
    def close(self):
        if self.handle:
            self.handle.close();self.handle=None
    def check(self):
        self.check_dest()
        if self.dir_id(self.folder)!=self.identity:raise ValueError("Journal foi alterado.")
    def path(self,id):
        self.valid_id(id);return self.folder/(id+".json")
    def _validate(self,doc,id):
        if not isinstance(doc,dict) or set(doc)!={"state","entry","stage","identity"} or doc["state"] not in ("receiving","ready","committed"):raise ValueError("Registro inválido.")
        e=doc["entry"]
        if not isinstance(e,dict) or set(e)!={"id","name","name_b64","size","sha256"} or e["id"]!=id or self.decode_name(e["name_b64"])!=e["name"] or type(e["size"]) is not int or not 0<=e["size"]<=64*1024**3 or not isinstance(e["sha256"],str) or not re.fullmatch("[0-9a-f]{64}",e["sha256"]):raise ValueError("Metadados inválidos.")
        stage=doc["stage"];identity=doc["identity"]
        if not isinstance(stage,str) or not re.fullmatch(r"\.ponte-stage-[A-Za-z0-9_-]+\.part",stage) or not isinstance(identity,list) or len(identity)!=2 or any(type(a)is not int or a<0 for a in identity):raise ValueError("Staging inválido.")
        return doc
    def load(self,id):
        self.check();p=self.path(id);st=self.no_reparse(p)
        if not stat.S_ISREG(st.st_mode) or st.st_size>8192:raise ValueError("Registro inválido.")
        return self._validate(json.loads(p.read_text(encoding="utf-8")),id)
    def write(self,state,entry,stage,identity):
        self.check();id=entry["id"];p=self.path(id)
        doc=self._validate({"state":state,"entry":entry,"stage":stage,"identity":identity},id)
        try:
            old=self.no_reparse(p)
            if not stat.S_ISREG(old.st_mode):raise ValueError("Registro inválido.")
        except FileNotFoundError:pass
        fd,temp=tempfile.mkstemp(prefix=".record-",suffix=".tmp",dir=self.folder);t=Path(temp)
        try:
            with os.fdopen(fd,"w",encoding="utf-8",newline="\n") as f:
                json.dump(doc,f,ensure_ascii=False,separators=(",",":"));f.flush();os.fsync(f.fileno())
            self.check();self.no_reparse(t)
            if os.name=="nt":
                import ctypes
                from ctypes import wintypes
                move=ctypes.WinDLL("kernel32",use_last_error=True).MoveFileExW;move.argtypes=(wintypes.LPCWSTR,wintypes.LPCWSTR,wintypes.DWORD);move.restype=wintypes.BOOL
                if not move(str(t),str(p),9):raise OSError(ctypes.get_last_error(),"journal commit refused")
            else:
                os.replace(t,p)
                fd=os.open(self.folder,os.O_RDONLY|os.O_DIRECTORY)
                try:os.fsync(fd)
                finally:os.close(fd)
        finally:
            if t.exists():
                try:self.check();self.no_reparse(t);t.unlink()
                except (OSError,ValueError):pass
    def remove(self,id):
        self.check();p=self.path(id)
        try:self.no_reparse(p);p.unlink()
        except FileNotFoundError:pass
    def recover(self):
        self.check();result={}
        # Only read files within the journal matching a canonical UUID filename.
        names=[p for p in self.folder.iterdir() if re.fullmatch(r"[0-9a-f-]{36}\.json",p.name)]
        if len(names)>100000:raise ValueError("Journal excedeu limite; revisão manual necessária.")
        for p in names:
            id=p.stem;doc=self.load(id);e=doc["entry"];stage=self.dest/doc["stage"];target=self.dest/e["name"]
            if doc["state"]=="committed":result[id]=e;continue
            # A 'ready' intent identifies the exact fsynced staging inode before atomic move.
            # If power loss occurred after move, rehash the target only when inode matches.
            found=False
            if doc["state"]=="ready":
                try:
                    st=self.no_reparse(target)
                    if stat.S_ISREG(st.st_mode) and ident(st)==doc["identity"] and self.sha_file(target)==(e["size"],e["sha256"]):
                        self.write("committed",e,doc["stage"],doc["identity"]);result[id]=e;found=True
                except FileNotFoundError:pass
            # Only remove the exact staging file owned by this record, never a destination.
            try:
                st=self.no_reparse(stage)
                if stat.S_ISREG(st.st_mode) and ident(st)==doc["identity"]:stage.unlink()
            except FileNotFoundError:pass
            if not found:self.remove(id)
        return result
