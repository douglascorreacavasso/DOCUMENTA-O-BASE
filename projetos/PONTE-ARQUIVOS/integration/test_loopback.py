"""Interop fixture: real JVM PinnedClient + real Python receiver, loopback only, generated fixtures."""
from pathlib import Path
import argparse, tempfile, os, sys, subprocess, json, hashlib, time
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--desktop",type=Path,required=True)
    p.add_argument("--fixture",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--temp",type=Path,required=True)
    q=p.parse_args()
    sys.path.insert(0,str(q.desktop.resolve()))
    from receiver import serve
    home=q.fixture.resolve()
    cp=os.pathsep.join([str(home/"classes"),str(home/"lib"/"*")])
    report={"scope":"JVM client real Android source + Python Windows receiver, loopback, temporary synthetic files only; no Android SAF/emulator/phone","platform":sys.platform,"phases":[]}
    def java(endpoint,pin,code,phase,src,**extra):
        v=dict(endpoint=endpoint,pin=pin,code=code,phase=phase,source_dir=str(src),**extra)
        res=subprocess.run(["java","-cp",cp,"br.com.ponte.arquivos.InterOpClient"],input=json.dumps(v),text=True,capture_output=True,timeout=45)
        if res.returncode:
            # stderr is Java diagnostic without tokens/codes; do not expose input JSON or secrets.
            print("Java fixture failed phase",phase, "exit",res.returncode,file=sys.stderr)
            print(res.stderr[-1500:],file=sys.stderr)
            raise RuntimeError("interop phase failed")
        return json.loads(res.stdout.strip())
    with tempfile.TemporaryDirectory(prefix="ponte-interop-",dir=q.temp.resolve()) as t:
        root=Path(t);src=root/"source";dest=root/"dest";src.mkdir();dest.mkdir()
        (src/"copiar.data").write_bytes(b"SYNTHETIC-COPY\0"+bytes(range(256))*1024)
        (src/"mover.data").write_bytes(b"SYNTHETIC-MOVE")
        (src/"erro.data").write_bytes(b"SYNTHETIC-BAD")
        copied=digest(src/"copiar.data");moved=digest(src/"mover.data")
        s,r,pin,_=serve("127.0.0.1",0,dest,limit=4*1024*1024)
        port=s.server_address[1];endpoint="https://127.0.0.1:"+str(port)
        try:
            init=java(endpoint,pin,r.new_code(),"initial",src)
            old=init.pop("_old_receipt")
            assert digest(dest/"copiar-fixture.txt")==copied and digest(dest/"mover-fixture.txt")==moved
            assert (src/"copiar.data").exists() and not (src/"mover.data").exists() and (src/"erro.data").exists()
            assert not (dest/"erro-fixture.txt").exists()
            assert len([x for x in dest.iterdir() if x.is_file()])==2
            report["phases"].append(init)
        finally:s.close_receiver()
        # Actual new TLS cert and token. Try same port, fail safely if runner socket TIME_WAIT disallows it.
        try:s,r,pin2,_=serve("127.0.0.1",port,dest,limit=4*1024*1024)
        except OSError:s,r,pin2,_=serve("127.0.0.1",0,dest,limit=4*1024*1024)
        new_endpoint="https://127.0.0.1:"+str(s.server_address[1])
        try:
            assert pin2!=pin
            result=java(new_endpoint,pin2,r.new_code(),"restart",src,old_receipt=old,old_endpoint=endpoint,old_pin=pin)
            report["phases"].append(result)
            orig=dest/"copiar-fixture.txt";old_data=orig.read_bytes()
            orig.write_bytes(bytes([old_data[0]^1])+old_data[1:]) # same length, SHA mismatch
            result=java(new_endpoint,pin2,r.new_code(),"corrupt",src)
            assert digest(src/"copiar.data")==copied
            report["phases"].append(result)
        finally:s.close_receiver()
    report["passed"]=True
    q.out.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps(report))
if __name__=="__main__":main()
