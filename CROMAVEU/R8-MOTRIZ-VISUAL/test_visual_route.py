"""Actual candidate MiningHandler class, executed with isolated local HTTP base; no miner import."""
import ast, copy, hashlib, json, sys, threading, unittest, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'candidate'))
from motriz_visual_api import analyze
class Handler(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def local(self):return self.headers.get('Host')==f'127.0.0.1:{self.server.server_port}'
    def j(self,n,obj):
        b=json.dumps(obj).encode();self.send_response(n);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
    def do_POST(self):return self.j(404,{'error':'not found'})
# Parse only the real class, avoiding production startup and miner dependencies.
src=R/'entry_final.py';node=next(x for x in ast.parse(src.read_text('utf8')).body if isinstance(x,ast.ClassDef) and x.name=='MiningHandler')
exec(compile(ast.Module(body=[node],type_ignores=[]),str(src),'exec'),globals())
T=dict(surface='#000000',primary='#00AABB',accent='#CC3333',warm='#795500',success='#557700',ink='#FFFFFF')
class VisualTest(unittest.TestCase):
    def setUp(self):
        self.s=ThreadingHTTPServer(('127.0.0.1',0),MiningHandler)
        self.th=threading.Thread(target=self.s.serve_forever,daemon=True);self.th.start()
        self.url=f'http://127.0.0.1:{self.s.server_port}'
    def tearDown(self):
        self.s.shutdown();self.s.server_close();self.th.join(2)
    def call(self,t,profile='neon_futuro',origin=None,extra=None):
        obj={'tokens':t,'estilo':profile,**(extra or {})}
        req=urllib.request.Request(self.url+'/api/motriz/direcao-visual',data=json.dumps(obj).encode(),headers={'Origin':origin or self.url,'Content-Type':'application/json'})
        try:
            with urllib.request.urlopen(req,timeout=5) as r:return r.status,json.loads(r.read())
        except urllib.error.HTTPError as ex:
            with ex:return ex.code,json.loads(ex.read())
    def test_native_route_positive(self):
        t=copy.deepcopy(T);status,r=self.call(t)
        self.assertEqual(status,200);self.assertEqual(t,T)
        self.assertEqual(r['sugestao'],'triadico')
        self.assertGreater(r['score_melhor'],r['score_atual']+.005)
        self.assertEqual(r['contrastes'][0]['razao'],21.0)
        for v in r['alternativas'].values():
            for k in ('surface','primary','ink'):self.assertEqual(v[k],T[k])
        self.assertEqual(self.call(t)[1],r)
    def test_secondary_text_gate(self):
        t={**T,'textSecondary':'#111111'}
        status,r=self.call(t);self.assertEqual(status,200);self.assertTrue(r['bloqueado']);self.assertIsNone(r['sugestao'])
    def test_primary_text_gate(self):
        status,r=self.call({**T,'ink':'#000000'});self.assertEqual(status,200);self.assertTrue(r['bloqueado']);self.assertEqual(r['direcao']['estado'],'abstencao')
    def test_scope(self):
        self.assertEqual(self.call(T,origin='https://example.invalid')[0],403)
        self.assertEqual(self.call(T,extra={'project':'not accepted'})[0],422)
        self.assertEqual(self.call(T,profile='unknown')[0],422)
        self.assertEqual(self.call({**T,'accent':'bad'})[0],422)
    def test_rollback_source_files(self):
        m=json.loads((R/'OVERLAY-MANIFEST.json').read_text('utf8'))
        assert m['installed_unchanged']
        for name,digest in m['payload'].items():
            self.assertEqual(hashlib.sha256((R/name).read_bytes()).hexdigest(),digest)
        if (R/'rollback').exists():
            for name,digest in m['base'].items():
                self.assertEqual(hashlib.sha256((R/'rollback'/name).read_bytes()).hexdigest(),digest)
            self.assertEqual((R/'rollback'/'candidate/core.mjs').read_bytes(),(R/'candidate/core.mjs').read_bytes())
if __name__=='__main__':unittest.main()
