"""Cache invariants only, using fixed toy summaries; no hardware routes or DB."""
import copy,hashlib,json,pathlib,subprocess,sys,threading,unittest
from dataclasses import replace
from unittest.mock import patch
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from praxis import core
from praxis.toy_batch import ToyBatch,scene,_key,run,json_call,local_server,signed_source
ROOT=pathlib.Path(__file__).resolve().parents[1]
def request(enabled=False):
    return {'schema':'praxis.toy-summary-batch/1','origin':'synthetic-toy','experimental':enabled,'batches':[{'scene':'dev_clear','revision':0,'seed':71111,'count':2},{'scene':'dev_clear','revision':0,'seed':71112,'count':2},{'scene':'dev_block','revision':0,'seed':71111,'count':1},{'scene':'dev_block','revision':0,'seed':71111,'count':1}]}
class TestToy(unittest.TestCase):
    def test_source_and_default(self):
        self.assertTrue(signed_source())
        a=run(request());b=run(request(True))
        self.assertEqual(a['results'],b['results']);self.assertFalse(a['cache']['enabled'])
        self.assertEqual(a['cache']['hits'],0);self.assertEqual(b['cache']['hits'],2)
        self.assertFalse(b['hardware']);self.assertFalse(b['promoted'])
        self.assertTrue(all(set(r)<= {'seed','verified','length','strategy','error'} for g in b['results'] for r in g['results']))
    def test_hit_reverified_and_corruption(self):
        c=ToyBatch(True);s=scene('dev_clear',0);seed=71201
        a=c.query(s,seed)
        self.assertTrue(a['verified'])
        with patch.object(core,'verify',wraps=core.verify) as v:
            self.assertEqual(a,c.query(s,seed));self.assertEqual(v.call_count,1)
        k=_key(s,seed);typ,data=c.cache[k];c.cache[k]=(typ,((),(),data[2],data[3]))
        self.assertEqual(c.query(s,seed),a);self.assertEqual(c.invalidations,1)
    def test_negative_exact_and_revision(self):
        c=ToyBatch(True);s=scene('dev_block',0);seed=71202
        a=c.query(s,seed);self.assertFalse(a['verified'])
        with patch.object(core,'plan_task',side_effect=AssertionError('cache miss')):
            self.assertEqual(c.query(s,seed),a)
        changed=scene('dev_block',1);self.assertNotEqual(_key(s,seed),_key(changed,seed))
        c.query(changed,seed);self.assertEqual(c.misses,2)
        c.query(s,seed+1);self.assertEqual(c.misses,3)
    def test_key_all_fields(self):
        s=scene('dev_clear',0);base=_key(s,71301)
        for changed in [replace(s,name='edited'),replace(s,source=(.4,.4)),replace(s,target=(.4,.3)),replace(s,obstacles=(core.Circle(.2,.2,.02),)),replace(s,radius=.04),replace(s,initial=(1.7,-1.1)),replace(s,lengths=(.57,.49))]:
            self.assertNotEqual(base,_key(changed,71301))
        self.assertNotEqual(base,_key(s,71302))
    def test_lru_and_pin_fallback(self):
        c=ToyBatch(True,limit=1);s=scene('dev_clear',0)
        c.query(s,71310);c.query(s,71311);self.assertEqual(c.evictions,1)
        c.query(s,71310);self.assertEqual(c.misses,3);self.assertEqual(len(c.cache),1)
        c.clear();self.assertEqual(len(c.cache),0)
        with patch('praxis.toy_batch.signed_source',return_value=False):
            f=ToyBatch(True);self.assertFalse(f.enabled);self.assertEqual(f.query(s,71310),ToyBatch(False).query(s,71310))
    def test_malformed_and_fixed_scene_only(self):
        for d in (None,dict(request(),origin='real'),dict(request(),experimental='yes'),dict(request(),batches=[{'scene':'unknown','revision':0,'seed':1,'count':1}]),dict(request(),batches=[{'scene':'dev_clear','revision':True,'seed':1,'count':1}]),dict(request(),hardware=True)):
            with self.assertRaises(ValueError):run(d)
        with self.assertRaises(ValueError):ToyBatch(True).query(replace(scene('dev_clear',0),name='external'),1)
        with self.assertRaises(ValueError):json_call(' '*20001)
    def test_cli_actual(self):
        d=request(True)
        r=subprocess.run([sys.executable,'-B','-m','praxis.toy_batch'],cwd=ROOT,input=json.dumps(d),text=True,capture_output=True,check=True)
        self.assertEqual(json.loads(r.stdout),run(d))
        bad=subprocess.run([sys.executable,'-B','-m','praxis.toy_batch'],cwd=ROOT,input=json.dumps(dict(d,origin='real')),text=True,capture_output=True)
        self.assertNotEqual(bad.returncode,0)
    def test_http_actual(self):
        srv=local_server();t=threading.Thread(target=srv.serve_forever,daemon=True);t.start()
        url=f'http://127.0.0.1:{srv.server_port}'
        def call(d,origin=url,path='/api/toy-summary-batch'):
            r=Request(url+path,json.dumps(d).encode(),{'Content-Type':'application/json','Origin':origin})
            try:
                with urlopen(r,timeout=8) as x:return x.status,json.load(x)
            except HTTPError as e:
                with e:return e.code,json.load(e)
        try:
            d=request(True);code,value=call(d);self.assertEqual(code,200);self.assertEqual(value,run(d))
            self.assertEqual(call(d,'https://example.invalid')[0],403)
            self.assertEqual(call(dict(d,origin='real'))[0],400)
            self.assertEqual(call(d,path='/api/physical')[0],404)
        finally:srv.shutdown();srv.server_close();t.join(5)
    def test_frozen_holdout(self):
        p=ROOT/'experiments'/'toy_batch';h=json.loads((p/'holdout-result.json').read_text());d=json.loads((p/'dev-result.json').read_text())
        sha=hashlib.sha256((p/'protocol.json').read_bytes().replace(b'\r\n',b'\n')).hexdigest();self.assertEqual(h['protocol_sha256'],sha);self.assertEqual(d['protocol_sha256'],sha)
        self.assertFalse(h['promoted']);self.assertEqual(len(h['runs']),3)
if __name__=='__main__':unittest.main(verbosity=2)