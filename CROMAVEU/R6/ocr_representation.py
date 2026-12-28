"""Candidate OCR-only representation. Preserves original crop, native geometry and one item identity."""
from pathlib import Path
from PIL import Image,ImageOps
import hashlib,io,json,re,os
SCHEMA='cromaveu.derived-ocr-representation/1'
ID=re.compile(r'^[0-9a-f]{64}$')
NAME=re.compile(r'^derived-native/(?:([A-Za-z0-9_-]{1,48})/)?([0-9a-f]{64})/(\d+)_(\d+)_(\d+)_(\d+)/screen-(\d+)\.png$')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def req(x,msg):
 if not x:raise ValueError(msg)
def seed(c):
 c.execute("""create table if not exists ocr_representations(native_sha text primary key references items(sha),parent_sha text not null,bbox text not null,visual_sha text not null,path text not null,native_size text not null,visual_size text not null,method text not null,basis_sha text not null,state text not null check(state='ocr_only_assisted_hypothesis'),parent_role text not null check(parent_role in ('mined_item','source_board')),domain text not null)""")
def _meta(row):
 return {'schema':SCHEMA,'native_sha':row[0],'parent_sha':row[1],'bbox':json.loads(row[2]),'visual_sha':row[3],'path':row[4],'native_size':json.loads(row[5]),'visual_size':json.loads(row[6]),'method':row[7],'basis_sha':row[8],'state':row[9],'parent_role':row[10],'domain':row[11],'new_independent_source':False,'promotion':False}
def register(miner,h,target,basis):
 req(isinstance(h,str) and ID.fullmatch(h) and isinstance(basis,str) and ID.fullmatch(basis),'sha')
 req(type(target)is int and target==1200,'only 1200 OCR representation')
 with miner.lock,miner.conn() as c:
  seed(c)
  old=c.execute('select * from ocr_representations where native_sha=?',(h,)).fetchone()
  if old:
   m=_meta(old);req(m['basis_sha']==basis,'representation conflict');validate(m,Path(c.execute('select path from items where sha=?',(h,)).fetchone()[0]));return {**m,'replayed':True}
  i=c.execute("select path,provenance,state from items where sha=? and not exists(select 1 from quarantine q where q.sha=items.sha)",(h,)).fetchone()
  req(i and i[2]=='pending' and not c.execute('select 1 from checkpoints where sha=?',(h,)).fetchone(),'pending derived source required')
  name=json.loads(i[1]).get('relative_name','');m=NAME.fullmatch(name);req(m is not None,'derived native provenance required')
  domain=m[1] or 'unclassified';parent=m[2];box=tuple(map(int,m.groups()[2:6]));p=c.execute("select path from items where sha=? and state='done' and not exists(select 1 from quarantine q where q.sha=items.sha)",(parent,)).fetchone()
  parent_role='mined_item'
  if p is None:
   p=c.execute("select path,domain from source_boards where sha=? and role='provenance_only'",(parent,)).fetchone()
   req(p and domain==p[1],'source board provenance/domain');parent_role='source_board'
  req(p and sha(p[0])==parent and sha(i[0])==h,'source identity')
  with Image.open(p[0]) as source:
   s=ImageOps.exif_transpose(source).convert('RGB');req(0<=box[0]<box[2]<=s.width and 0<=box[1]<box[3]<=s.height,'bbox');crop=s.crop(box)
  with Image.open(i[0]) as native:n=native.convert('RGB');req(n.size==crop.size and n.tobytes()==crop.tobytes(),'not exact native crop')
  req(max(n.size)<1200,'no interpolation needed')
  factor=1200/max(n.size);size=tuple(round(k*factor) for k in n.size)
  visual=n.resize(size,Image.Resampling.LANCZOS);buf=io.BytesIO();visual.save(buf,'PNG');raw=buf.getvalue();vsha=hashlib.sha256(raw).hexdigest()
  folder=miner.base/'ocr-representations';folder.mkdir(exist_ok=True);path=folder/(h+'-'+vsha+'.png')
  if not path.exists():
   with path.open('xb') as stream:stream.write(raw)
  req(sha(path)==vsha,'representation hash')
  tup=(h,parent,json.dumps(box),vsha,str(path),json.dumps(n.size),json.dumps(size),'Lanczos 1200 pure interpolation; OCR only',basis,'ocr_only_assisted_hypothesis',parent_role,domain)
  c.execute('insert into ocr_representations values(?,?,?,?,?,?,?,?,?,?,?,?)',tup)
  return {**_meta(tup),'replayed':False}
def validate(m,p):
 req(sha(p)==m['native_sha'] and sha(m['path'])==m['visual_sha'],'representation identity')
 with Image.open(p) as raw:native=raw.convert('RGB')
 with Image.open(m['path']) as raw:visual=raw.convert('RGB')
 req(list(native.size)==m['native_size'] and list(visual.size)==m['visual_size'] and max(visual.size)==1200,'representation dims')
 req(native.resize(visual.size,Image.Resampling.LANCZOS).tobytes()==visual.tobytes(),'not pure interpolation')
 return visual
def load(miner,h,p):
 with miner.lock,miner.conn() as c:
  seed(c);row=c.execute('select * from ocr_representations where native_sha=?',(h,)).fetchone()
 if not row:return None
 m=_meta(row)
 with miner.lock,miner.conn() as c:
  parent=c.execute("select path from source_boards where sha=? and role='provenance_only'",(m['parent_sha'],)).fetchone() if m['parent_role']=='source_board' else c.execute("select path from items where sha=? and state='done' and not exists(select 1 from quarantine q where q.sha=items.sha)",(m['parent_sha'],)).fetchone()
 req(parent and sha(parent[0])==m['parent_sha'],'parent changed or quarantined')
 validate(m,p);return m
def assisted_words(p,native_image,meta,recognize):
 visual=validate(meta,p)
 words=recognize(visual,lang='por+eng',psm=11,executable=os.environ.get('CV_TESSERACT','tesseract'))
 sx=native_image.width/visual.width;sy=native_image.height/visual.height
 out=[]
 for word in words:
  x,y,X,Y=word['box']
  box=[max(0,min(native_image.width-1,round(x*sx))),max(0,min(native_image.height-1,round(y*sy))),max(1,min(native_image.width,round(X*sx))),max(1,min(native_image.height,round(Y*sy)))]
  if box[2]<=box[0]:box[2]=box[0]+1
  if box[3]<=box[1]:box[3]=box[1]+1
  out.append({**word,'box':box})
 # Do not expose path; keep exact raw OCR plus coordinates, source/representation digests and candidate scope.
 receipt={k:v for k,v in meta.items() if k!='path'}
 receipt.update({'source_analysis_size':list(native_image.size),'raw_visual_ocr':words,'normalized_to_native_analysis_size':True,'ocr_only':True,'geometry_source':'native exact crop','no_new_detail_claim':True,'human_approved':False})
 return out,receipt
