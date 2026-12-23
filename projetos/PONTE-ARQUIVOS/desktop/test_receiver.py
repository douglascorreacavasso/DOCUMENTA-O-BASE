"""Real TLS loopback receiver tests; synthetic fixtures only, caller supplies scratch E: root."""
import base64,hashlib,hmac,http.client,io,json,os,ssl,tempfile,time,unittest,uuid
from pathlib import Path
from datetime import datetime,timezone
from cryptography import x509
from receiver import Receiver,serve,SCHEMA,decode_name,ApiError,valid_bind,no_reparse

def b64(s):return base64.urlsafe_b64encode(s.encode("utf-8")).decode().rstrip("=")
def digest(b):return hashlib.sha256(b).hexdigest()
def fresh():return str(uuid.uuid4())

def connect_pinned(port,fp):
    # Test client only: verify the exact DER pin + certificate validity before sending HTTP.
    # Android independently implements pinned TrustManager.
    ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT);ctx.check_hostname=False;ctx.verify_mode=ssl.CERT_NONE;ctx.minimum_version=ssl.TLSVersion.TLSv1_2
    c=http.client.HTTPSConnection("127.0.0.1",port,context=ctx,timeout=5);c.connect()
    cert=c.sock.getpeercert(binary_form=True);actual=digest(cert)
    x=x509.load_der_x509_certificate(cert);now=datetime.now(timezone.utc)
    if not hmac.compare_digest(actual,fp) or not x.not_valid_before_utc<=now<=x.not_valid_after_utc:
        c.close();raise ssl.SSLError("pin or certificate validity mismatch")
    return c

class ReceiverTests(unittest.TestCase):
    def setUp(self):
        p=Path(os.environ["PONTE_TEST_ROOT"])
        self.tmp=tempfile.TemporaryDirectory(prefix="ponte-test-",dir=p);self.dest=Path(self.tmp.name);self.now=0
        self.server,self.r,self.fp,self.thread=serve("127.0.0.1",0,self.dest,1024*1024,clock=lambda:self.now)
        self.port=self.server.server_address[1];self.code=self.r.new_code();self.token=self.pair(self.code)
    def tearDown(self):
        self.server.close_receiver();self.thread.join(2);self.tmp.cleanup()
    def files(self):return [p for p in self.dest.iterdir() if p.name!=".ponte-receipts"]
    def request(self,m,p,body=None,headers=None):
        c=connect_pinned(self.port,self.fp)
        try:
            c.request(m,p,body=body,headers=headers or {});r=c.getresponse();return r.status,json.loads(r.read())
        finally:c.close()
    def pair(self,code):
        status,d=self.request("POST","/v1/pair",json.dumps({"code":code}),{"Content-Type":"application/json"})
        self.assertEqual(status,200);self.assertEqual(d["expires_in"],12*3600);return d["token"]
    def headers(self,name,data,token=None,sha=None):
        return {"Authorization":"Bearer "+(self.token if token is None else token),"Content-Type":"application/octet-stream","X-File-Name-B64":b64(name),"X-File-SHA256":sha or digest(data),"Content-Length":str(len(data))}
    def put(self,i,name,data,sha=None,token=None):
        return self.request("PUT","/v1/files/"+i,data,self.headers(name,data,token,sha))
    def get(self,i,token=None):return self.request("GET","/v1/files/"+i,None,{"Authorization":"Bearer "+(self.token if token is None else token)})
    def check_receipt(self,body,i,name,data,token=None):
        self.assertEqual(body["schema"],SCHEMA);self.assertEqual(body["id"],i);self.assertEqual(body["name"],name);self.assertEqual(body["size"],len(data));self.assertEqual(body["sha256"],digest(data));self.assertEqual(body["status"],"committed")
        msg="\n".join([i,b64(name),str(len(data)),digest(data),"committed"]).encode("ascii")
        self.assertEqual(body["receipt"],hmac.new((token or self.token).encode(),msg,hashlib.sha256).hexdigest())
    def test_health_and_pin(self):
        self.assertEqual(self.request("GET","/v1/health"),(200,{"schema":SCHEMA,"status":"ready"}))
        with self.assertRaises(ssl.SSLError):connect_pinned(self.port,"0"*64)
    def test_actual_stream_and_retry(self):
        data=(b"fixture0123456789"*30000);i=fresh();n="ação.txt"
        st,d=self.put(i,n,data);self.assertEqual(st,201);self.check_receipt(d,i,n,data);self.assertEqual((self.dest/n).read_bytes(),data)
        self.assertEqual(self.put(i,n,data),(200,d));self.assertEqual(self.get(i),(200,d))
        self.assertEqual(len(self.files()),1)
    def test_receipt_hmac_fixture(self):
        i="123e4567-e89b-42d3-a456-426614174000";entry={"id":i,"name":"arquivo.txt","name_b64":"YXJxdWl2by50eHQ","size":3,"sha256":digest(b"abc")}
        self.assertEqual(self.r.sign("ponte-test-token",entry)["receipt"],"7e08cd4f2079da66063424505e7f0e4adaa81076d20884fc3d6408b85fd56d92")
    def test_collision_and_id_conflict(self):
        i=fresh();self.assertEqual(self.put(i,"file.txt",b"abc")[0],201)
        self.assertEqual(self.put(fresh(),"file.txt",b"def")[0],409);self.assertEqual(self.put(i,"other.txt",b"abc")[0],409);self.assertEqual((self.dest/"file.txt").read_bytes(),b"abc")
    def test_no_traversal_reserved_ads(self):
        for name in ("../escape.txt","a/b","a\\b","E:\\file","x:ads","CON.txt","LPT1.bin","..",".hidden","end.","trail ","CONIN$","bad\u202ename"):
            with self.subTest(name=name):self.assertEqual(self.put(fresh(),name,b"x")[0],400)
        self.assertEqual(self.files(),[])
    def test_wrong_hash_no_stage(self):
        self.assertEqual(self.put(fresh(),"wrong.txt",b"abc","0"*64)[0],422);self.assertEqual(self.files(),[])
    def test_bad_token_and_unknown_id(self):
        self.assertEqual(self.put(fresh(),"bad.txt",b"x",token="bad")[0],401);self.assertEqual(self.get(fresh())[0],404);self.assertEqual(self.files(),[])
    def test_pair_attempts_and_expiry(self):
        c=self.r.new_code();bad="0"*8 if c!="0"*8 else "1"*8
        for _ in range(5):self.assertEqual(self.request("POST","/v1/pair",json.dumps({"code":bad}),{"Content-Type":"application/json"})[0],401)
        self.assertEqual(self.request("POST","/v1/pair",json.dumps({"code":c}),{"Content-Type":"application/json"})[0],401)
        c=self.r.new_code();self.now=301;self.assertEqual(self.request("POST","/v1/pair",json.dumps({"code":c}),{"Content-Type":"application/json"})[0],401)
        self.now=12*3600+1;self.assertEqual(self.get(fresh())[0],401)
    def test_code_one_use_and_repair(self):
        i=fresh();self.assertEqual(self.put(i,"once.txt",b"abc")[0],201)
        self.assertEqual(self.request("POST","/v1/pair",json.dumps({"code":self.code}),{"Content-Type":"application/json"})[0],401)
        new=self.pair(self.r.new_code());self.assertEqual(self.get(i)[0],401)
        st,d=self.get(i,new);self.assertEqual(st,200);self.check_receipt(d,i,"once.txt",b"abc",new)
        self.assertEqual(self.put(i,"once.txt",b"abc",token=new),(200,d))
    def test_interrupted_stream(self):
        i=fresh();data=b"x"*100000;c=connect_pinned(self.port,self.fp)
        c.putrequest("PUT","/v1/files/"+i)
        for k,v in self.headers("cut.bin",data).items():c.putheader(k,v)
        c.endheaders();c.send(data[:100])
        deadline=time.monotonic()+4
        while time.monotonic()<deadline and i not in self.r.pending:time.sleep(.03)
        self.assertIn(i,self.r.pending);c.close()
        deadline=time.monotonic()+5
        while time.monotonic()<deadline and (self.r.pending or self.files()):time.sleep(.03)
        self.assertEqual(self.get(i)[0],404);self.assertFalse((self.dest/"cut.bin").exists());self.assertEqual(self.files(),[])
        self.assertEqual(self.put(i,"cut.bin",data)[0],201)
    def test_max_size_and_transfer_encoding(self):
        data=b"x";headers=self.headers("large.bin",data);headers["Content-Length"]=str(self.r.limit+1)
        self.assertEqual(self.request("PUT","/v1/files/"+fresh(),data,headers)[0],413)
        headers=self.headers("chunked.bin",data);headers["Transfer-Encoding"]="chunked"
        self.assertEqual(self.request("PUT","/v1/files/"+fresh(),data,headers)[0],400)
        self.assertEqual(self.files(),[])
    def test_restart_receipt(self):
        i=fresh();self.assertEqual(self.put(i,"restart.txt",b"restart")[0],201)
        self.server.close_receiver();self.thread.join(2)
        self.server,self.r,self.fp,self.thread=serve("127.0.0.1",0,self.dest,1024*1024,clock=lambda:self.now)
        self.port=self.server.server_address[1];new=self.pair(self.r.new_code());st,d=self.get(i,new)
        self.assertEqual(st,200);self.check_receipt(d,i,"restart.txt",b"restart",new)
        self.assertEqual(self.put(i,"restart.txt",b"restart",token=new),(200,d));self.assertEqual(len(self.files()),1)
    def test_exclusive_journal_lock(self):
        with self.assertRaises(ValueError):Receiver(self.dest)
    def restart(self):
        self.server.close_receiver();self.thread.join(2)
        self.server,self.r,self.fp,self.thread=serve("127.0.0.1",0,self.dest,1024*1024,clock=lambda:self.now)
        self.port=self.server.server_address[1];self.token=self.pair(self.r.new_code())
    def test_crash_after_atomic_move(self):
        from journal import ident
        from receiver import commit_no_overwrite
        i=fresh();data=b"crash-window";name="recovered.txt";e={"id":i,"name":name,"name_b64":b64(name),"size":len(data),"sha256":digest(data)}
        fd,p=tempfile.mkstemp(prefix=".ponte-stage-",suffix=".part",dir=self.dest);stage=Path(p)
        with os.fdopen(fd,"wb") as f:f.write(data);f.flush();os.fsync(f.fileno());identity=ident(os.fstat(f.fileno()))
        self.r.journal.write("ready",e,stage.name,identity);commit_no_overwrite(stage,self.dest/name)
        self.restart();st,d=self.get(i);self.assertEqual(st,200);self.check_receipt(d,i,name,data)
    def test_crash_receiving_cleanup(self):
        from journal import ident
        i=fresh();data=b"complete";name="not-yet.txt";e={"id":i,"name":name,"name_b64":b64(name),"size":len(data),"sha256":digest(data)}
        fd,p=tempfile.mkstemp(prefix=".ponte-stage-",suffix=".part",dir=self.dest);stage=Path(p)
        with os.fdopen(fd,"wb") as f:f.write(b"partial");f.flush();os.fsync(f.fileno());identity=ident(os.fstat(f.fileno()))
        self.r.journal.write("receiving",e,stage.name,identity);self.restart();self.assertEqual(self.get(i)[0],404);self.assertEqual(self.files(),[])
    def test_concurrent_collision(self):
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(2) as ex:
            f1=ex.submit(self.put,fresh(),"race.txt",b"a"*30000);f2=ex.submit(self.put,fresh(),"race.txt",b"b"*30000)
            self.assertEqual(sorted([f1.result()[0],f2.result()[0]]),[201,409])
        self.assertEqual(len(self.files()),1);self.assertIn((self.dest/"race.txt").read_bytes(),[b"a"*30000,b"b"*30000])
    def test_empty_file(self):
        i=fresh();st,d=self.put(i,"empty.txt",b"");self.assertEqual(st,201);self.check_receipt(d,i,"empty.txt",b"")
    def test_changed_file_no_receipt(self):
        i=fresh();self.assertEqual(self.put(i,"altered.txt",b"abc")[0],201)
        (self.dest/"altered.txt").write_bytes(b"def");self.assertEqual(self.get(i)[0],409)
    def test_invalid_uuid(self):
        self.assertEqual(self.put("../x","f.txt",b"x")[0],400)
    def test_ping_signals(self):
        self.assertEqual(self.request("GET","/v1/ping")[0],401);self.r.internet=True;self.now=50
        h={"Authorization":"Bearer "+self.token};st,d=self.request("GET","/v1/ping",headers={**h,"X-Internet":"0"})
        self.assertEqual((st,d["status"],d["internet"]),(200,"linked",True));self.assertIs(self.r.peer_internet,False);self.assertEqual(self.r.last_seen,50)
        self.assertEqual(self.request("GET","/v1/ping",headers={**h,"X-Internet":"x"})[0],400);self.r.disconnect();self.assertEqual(self.request("GET","/v1/ping",headers=h)[0],401);self.assertIsNone(self.r.last_seen)
    def test_no_remote_delete(self):
        i=fresh();self.assertEqual(self.put(i,"keep.txt",b"x")[0],201);self.assertEqual(self.request("DELETE","/v1/files/"+i,headers={"Authorization":"Bearer "+self.token})[0],404);self.assertEqual((self.dest/"keep.txt").read_bytes(),b"x")

class LocalTests(unittest.TestCase):
    def test_bind_refuses_public_wildcard(self):
        for ip in ("0.0.0.0","8.8.8.8","::1","224.1.1.1"):
            with self.assertRaises(ValueError):valid_bind(ip)
        self.assertEqual(valid_bind("192.168.1.42"),"192.168.1.42")
    def test_reparse(self):
        p=Path(os.environ["PONTE_TEST_ROOT"])
        with tempfile.TemporaryDirectory(dir=p) as d:
            a=Path(d)/"real";a.mkdir();b=Path(d)/"link"
            try:b.symlink_to(a,target_is_directory=True)
            except OSError:self.skipTest("Criação de symlink não permitida neste Windows")
            with self.assertRaises(ValueError):no_reparse(b)
    def test_noncanonical_base64(self):
        for b in ("YQ==","!bad","YR"):
            with self.assertRaises(ApiError):decode_name(b)
if __name__=="__main__":unittest.main(verbosity=2)
