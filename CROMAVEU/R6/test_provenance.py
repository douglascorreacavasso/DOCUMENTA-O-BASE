"""Synthetic actual registry/representation tests; never use production DB."""
import io,json,sqlite3,tempfile,threading,unittest,hashlib
from pathlib import Path
from contextlib import contextmanager
from PIL import Image,ImageDraw
import source_boards as boards,ocr_representation as ocr
class FixtureMiner:
 def __init__(self,base):
  self.base=base;self.lock=threading.RLock();self.db=base/'fixture.sqlite'
  with self.conn() as c:
   c.executescript('create table items(sha text primary key,path text,provenance text,state text);create table quarantine(sha text);create table checkpoints(sha text);')
 @contextmanager
 def conn(self):
  con=sqlite3.connect(self.db)
  try:
   with con:yield con
  finally:con.close()
def h(b):return hashlib.sha256(b).hexdigest()
def png(im):
 b=io.BytesIO();im.save(b,'PNG');return b.getvalue()
class TestProvenance(unittest.TestCase):
 def test_board_and_ocr_identity(self):
  with tempfile.TemporaryDirectory() as tmp:
   m=FixtureMiner(Path(tmp));im=Image.new('RGB',(160,100),'#123456');ImageDraw.Draw(im).rectangle((12,20,110,70),fill='#abcdef');raw=png(im);parent=h(raw)
   b=boards.register(m,raw,parent,'fixture','generated.png');self.assertFalse(b['active_item_created']);self.assertTrue(boards.register(m,raw,parent,'fixture','generated.png')['duplicate'])
   with self.assertRaises(ValueError):boards.register(m,raw,'0'*64,'fixture','generated.png')
   with self.assertRaises(ValueError):boards.register(m,raw,parent,'different','generated.png')
   crop=im.crop((10,10,110,90));r=png(crop);native=h(r);path=m.base/'crop.png';path.write_bytes(r)
   with m.conn() as c:c.execute('insert into items values(?,?,?,?)',(native,str(path),json.dumps({'relative_name':f'derived-native/fixture/{parent}/10_10_110_90/screen-1.png'}),'pending'))
   meta=ocr.register(m,native,1200,'a'*64);self.assertEqual(meta['visual_size'],[1200,960]);self.assertFalse(meta['new_independent_source']);self.assertTrue(ocr.register(m,native,1200,'a'*64)['replayed']);self.assertEqual(ocr.load(m,native,path)['parent_role'],'source_board')
   with m.conn() as c:self.assertEqual(c.execute('select count(*) from items').fetchone()[0],1)
   with self.assertRaises(ValueError):ocr.register(m,native,1200,'b'*64)
   Path(meta['path']).write_bytes(b'invalid')
   with self.assertRaises(ValueError):ocr.load(m,native,path)
if __name__=='__main__':unittest.main()
