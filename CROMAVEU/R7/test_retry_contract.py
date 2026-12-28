"""Synthetic test of actual candidate retry method; no real images/database."""
import tempfile,pathlib,sqlite3,threading,hashlib,json,unittest,io
from contextlib import contextmanager
from PIL import Image
import miner
class Fixture:
 def __init__(self,p):
  self.db=p/'fixture.sqlite';self.lock=threading.RLock();self.t=None
  with self.conn() as c:c.executescript('create table items(sha text primary key,path text,provenance text,state text,result text,error text,review text,updated real);create table checkpoints(sha text primary key,step integer,partial text,updated real);create table quarantine(sha text primary key,reason text,source text,updated real);create table audit(id integer primary key,sha text,action text,detail text,updated real);')
 @contextmanager
 def conn(self):
  c=sqlite3.connect(self.db)
  try:
   with c:yield c
  finally:c.close()
class TestRetry(unittest.TestCase):
 def test_audited_retry_scope(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d);f=Fixture(p);native=p/'synthetic.png';Image.new('RGB',(80,80),'#456789').save(native);h=hashlib.sha256(native.read_bytes()).hexdigest();part=json.dumps({'analysis_size':[80,80],'source_size':[80,80]});k=hashlib.sha256(part.encode()).hexdigest()
   with f.conn() as c:c.execute('insert into items values(?,?,?,?,?,?,?,?)',(h,str(native),'{}','error',None,'ValueError: Insufficient foreground','hypothesis',1));c.execute('insert into checkpoints values(?,?,?,?)',(h,1,part,1))
   with self.assertRaises(ValueError):miner.Miner.retry_foreground_error(f,h,'ValueError: other',k)
   with self.assertRaises(ValueError):miner.Miner.retry_foreground_error(f,h,'ValueError: Insufficient foreground','0'*64)
   q=miner.Miner.retry_foreground_error(f,h,'ValueError: Insufficient foreground',k);self.assertEqual(q['resume_step'],2);self.assertTrue(q['negative_preserved']);self.assertFalse(q['worker_started'])
   with f.conn() as c:
    self.assertEqual(c.execute('select state,error from items').fetchone(),('pending',None));self.assertEqual(json.loads(c.execute('select partial from checkpoints').fetchone()[0])['ota_status'],'abstained');self.assertEqual(json.loads(c.execute('select detail from audit').fetchone()[0])['checkpoint_sha'],k)
   with self.assertRaises(ValueError):miner.Miner.retry_foreground_error(f,h,'ValueError: Insufficient foreground',k)
if __name__=='__main__':unittest.main()
