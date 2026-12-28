"""Source board registry: provenance-only original image; never creates active mining item."""
from pathlib import Path
from PIL import Image,ImageOps
import json,hashlib,io,re
ID=re.compile(r'^[0-9a-f]{64}$');DOMAIN=re.compile(r'^[A-Za-z0-9_-]{1,48}$');NAME=re.compile(r'^[A-Za-z0-9_.-]{1,96}$')
def require(x,msg):
 if not x:raise ValueError(msg)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def seed(c):
 c.execute("""CREATE TABLE IF NOT EXISTS source_boards(sha TEXT PRIMARY KEY,path TEXT NOT NULL,width INTEGER NOT NULL,height INTEGER NOT NULL,format TEXT NOT NULL,domain TEXT NOT NULL,name TEXT NOT NULL,role TEXT NOT NULL CHECK(role='provenance_only'))""")
def register(miner,raw,declared_sha,domain,name):
 require(isinstance(raw,bytes) and 1<=len(raw)<=20_000_000 and ID.fullmatch(declared_sha or '') and hashlib.sha256(raw).hexdigest()==declared_sha,'source board SHA/scope')
 require(isinstance(domain,str) and DOMAIN.fullmatch(domain) and isinstance(name,str) and NAME.fullmatch(name),'domain/name')
 with Image.open(io.BytesIO(raw)) as image:
  require(image.format in ('PNG','JPEG','WEBP','TIFF','BMP') and image.width*image.height<=12_000_000 and min(image.size)>=64,'board dimensions/format')
  fmt=image.format;image.verify()
 with Image.open(io.BytesIO(raw)) as image:w,h=ImageOps.exif_transpose(image).size
 with miner.lock,miner.conn() as c:
  seed(c);old=c.execute('select * from source_boards where sha=?',(declared_sha,)).fetchone()
  if old:
   require(sha(old[1])==declared_sha and old[5]==domain,'board duplicate conflict/corruption')
   return {'sha':declared_sha,'duplicate':True,'role':'provenance_only','domain':old[5],'name':old[6],'size':[old[2],old[3]],'active_item_created':False}
  existing=c.execute('select path,state from items where sha=?',(declared_sha,)).fetchone()
  if existing:
   require(sha(existing[0])==declared_sha and existing[1]=='done','source already exists but not completed')
   return {'sha':declared_sha,'duplicate':True,'role':'existing_mined_item','domain':domain,'name':name,'size':[w,h],'active_item_created':False}
  d=miner.base/'source-boards';d.mkdir(exist_ok=True);p=d/(declared_sha+{'PNG':'.png','JPEG':'.jpg','WEBP':'.webp','TIFF':'.tiff','BMP':'.bmp'}[fmt])
  if not p.exists():
   with p.open('xb') as f:f.write(raw)
  require(sha(p)==declared_sha,'board file hash')
  c.execute('insert into source_boards values(?,?,?,?,?,?,?,?)',(declared_sha,str(p),w,h,fmt,domain,name,'provenance_only'))
  return {'sha':declared_sha,'duplicate':False,'role':'provenance_only','domain':domain,'name':name,'size':[w,h],'active_item_created':False}
def summary(miner):
 with miner.lock,miner.conn() as c:
  seed(c);rows=[{'sha':x[0],'size':[x[2],x[3]],'domain':x[5],'name':x[6],'role':x[7]} for x in c.execute('select * from source_boards order by sha')]
  return {'schema':'cromaveu.source-boards/1','count':len(rows),'boards':rows,'active_mining_sources_added':0,'scope':'provenance only; declared domain tags are not validated classifications'}
