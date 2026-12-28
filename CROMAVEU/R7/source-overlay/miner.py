from pathlib import Path
import hashlib,io,sqlite3,json,threading,sys,time,os,math
import numpy as np
import cv2
from PIL import Image
cv2.setNumThreads(1)
ROOT=Path(os.environ.get('CV_REFERENCE_ROOT',str(Path(__file__).resolve().parent/'references')))
OTA=Path(os.environ['CV_OTA_ROOT'])
CROTA=Path(os.environ['CV_OCROTA_MOTORS_ROOT'])
OWN=Path(os.environ.get('CV_OWN_IMAGE',str(Path(__file__).resolve().parent/'own-reference.png')))
sys.path.insert(0,str(OTA));sys.path.insert(0,str(CROTA))
from ota.material_appearance import inspect
from ocr_camadas import recognize
from contour_observation import observe_shape
from factories import derive
from ocr_representation import seed as seed_ocr_rep, register as register_ocr_rep, load as load_ocr_rep, assisted_words
from source_boards import seed as seed_source_boards, register as register_source_board, summary as source_boards_summary
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
PINS={str(x):sha(x) for x in [OTA/'ota/material_appearance.py',OTA/'ota/visao3d.py',CROTA/'ocr_camadas.py',CROTA/'contour_observation.py']}
def triage():
 try:
  d=json.loads((ROOT/'TRIAGEM-DESIGN.json').read_text(encoding='utf-8-sig'))
  return {k:{v['sha256']:v for v in d.get(k,[]) if isinstance(v,dict) and isinstance(v.get('sha256'),str)} for k in ('accepted','rejected','pending')}
 except (OSError,ValueError,TypeError):return {k:{} for k in ('accepted','rejected','pending')}
def catalog():
 rows=json.loads((ROOT/'CATALOGO-IMAGENS.json').read_text(encoding='utf-8-sig'))
 out=[]
 for x in rows:
  if x.get('sha256') not in triage()['accepted']:continue
  if x.get('estado')!='salva' or x.get('licenca') not in ('CC0','CC BY-SA 4.0','CC BY 4.0'):continue
  p=(ROOT/x['arquivo']).resolve()
  if not p.is_relative_to(ROOT.resolve()) or not p.is_file() or p.stat().st_size>20_000_000:continue
  if sha(p)!=x.get('sha256'):continue
  out.append((p,x['sha256'],{'tipo':'catalogo autorizado','licenca':x['licenca'],'licenca_url':x.get('licenca_url'),'pagina':x.get('pagina'),'autor':x.get('autor'),'titulo':x.get('titulo'),'triage':triage()['accepted'][x['sha256']]}))
 if OWN.is_file():out.append((OWN,sha(OWN),{'tipo':'captura própria CCS, local autorizada','licenca':'uso local do titular','titulo':'Cria Chat Studio – captura de teste R37'}))
 return out
class PauseCheckpoint(Exception):pass
def extract(p,progress=lambda *args:None,resume=None,ocr_rep=None):
 for n,s in PINS.items():
  if sha(Path(n))!=s:raise RuntimeError('engine source changed')
 with Image.open(p) as im:
  if im.width*im.height>12_000_000:raise ValueError('pixel budget')
  im=im.convert('RGB');W,H=im.size;im.thumbnail((1280,1280))
 w,h=im.size;rgb=np.asarray(im).copy()
 if min(w,h)<64:raise ValueError('imagem pequena')
 done=int((resume or {}).get('step',0));r=dict((resume or {}).get('partial',{}))
 def mark(n,part):
  r.update(part);progress(n,part)
 if done<1:mark(1,{"analysis_size":[w,h],"source_size":[W,H],"rgb_mean":rgb.mean(axis=(0,1)).tolist(),"rgb_std":rgb.std(axis=(0,1)).tolist()})
 else:
  if r.get('analysis_size')!=[w,h] or r.get('source_size')!=[W,H]:raise ValueError('checkpoint incompatible')
 if done<2:
  pad=max(3,min(w,h)//30)
  try:
   ota,mask=inspect(rgb,(pad,pad,w-2*pad,h-2*pad))
   cs,_=cv2.findContours(mask.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
   outline=[cv2.approxPolyDP(c,2,True).reshape(-1,2).tolist() for c in sorted(cs,key=cv2.contourArea,reverse=True)[:20] if cv2.contourArea(c)>30]
   mark(2,{"ota":ota,"ota_foreground_fraction":float(mask.mean()),"ota_outline":outline,"ota_status":"observed"})
  except ValueError as e:
   if 'Silhouette not resolved' not in str(e) and str(e)!='Insufficient foreground':raise
   mark(2,{"ota":None,"ota_status":"abstained","ota_reason":str(e),"ota_outline":[]})
 if done<3:
  try:
   crota=observe_shape(rgb)
   mark(3,{'crota':{'segmentation':crota['segmentation'],'mask_fraction':float(crota['mask'].mean()),'depth_kind':crota['depth_kind']}})
  except ValueError as e:mark(3,{'crota':None,'crota_reason':str(e),'crota_status':'abstained'})
 if done<4:
  words=recognize(im,lang='por+eng',psm=11,executable=os.environ.get('CV_TESSERACT','tesseract'))
  if ocr_rep is not None:
   assisted,representation=assisted_words(p,im,ocr_rep,recognize)
   mark(4,{'ocr':assisted,'native_ocr':words,'ocr_representation':representation})
  else:mark(4,{'ocr':words})
 if done<5:
  gray=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY)
  edge=cv2.Canny(gray,60,160)
  contours,hierarchy=cv2.findContours(cv2.dilate(edge,np.ones((2,2),np.uint8)),cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
  records=[]
  if hierarchy is not None:
   for i,c in enumerate(contours):
    x,y,bw,bh=cv2.boundingRect(c)
    if bw<12 or bh<10 or bw*bh<150:continue
    records.append({'id':i,'parent':int(hierarchy[0,i,3]),'box':[x,y,bw,bh],'area':round(cv2.contourArea(c),2),'hypothesis':'layout-region'})
  records=sorted(records,key=lambda v:v['box'][2]*v['box'][3],reverse=True)[:300]
  ids={x['id'] for x in records}
  for x in records:
   if x['parent'] not in ids:x['parent']=None
  pl=im.resize((160,160)).quantize(colors=8);pal=pl.getpalette()
  colors=[{'hex':'#%02x%02x%02x'%tuple(pal[i*3:i*3+3]),'fraction':round(n/25600,5)} for n,i in sorted(pl.getcolors(),reverse=True)]
  mark(5,{'regions':records,'palette':colors,'composition':{'edge_density':float((edge>0).mean()),'quadrants':[float((e>0).mean()) for e in [edge[:h//2,:w//2],edge[:h//2,w//2:],edge[h//2:,:w//2],edge[h//2:,w//2:]]]}})
 return {**r,'pins':PINS,'status':'hypothesis','no_depth_claim':True}
class Miner:
 def __init__(self,base):
  self.base=base; self.db=base/'design-mining.sqlite'; self.lock=threading.RLock();self.stop=threading.Event();self.t=None;self.stage='idle';self.watch=False;self.progress={};self.batch_id=None;base.mkdir(exist_ok=True)
  with self.conn() as c:
   c.execute("""create table if not exists items(sha text primary key,path text, provenance text, state text, result text, error text, review text,updated real)""")
   c.execute("update items set state='pending' where state='running'")
   c.execute("create table if not exists scans(id integer primary key,started real,finished real,done integer,errors integer,points integer)")
   c.execute("create table if not exists scan_items(scan integer,sha text,primary key(scan,sha))")
   c.execute("create table if not exists checkpoints(sha text primary key,step integer,partial text,updated real)")
   c.execute("create table if not exists quarantine(sha text primary key,reason text,source text,updated real)")
   c.execute("create table if not exists region_feedback(sha text,kind text,idx text,state text,updated real,primary key(sha,kind,idx))")
   c.execute("create table if not exists audit(id integer primary key,sha text,action text,detail text,updated real)")
   seed_ocr_rep(c)
   seed_source_boards(c)
   self.batch_id=next((r[0] for r in c.execute("select id from scans where finished is null order by id desc limit 1")),None)
  self.apply_triage()
 def conn(self):
  c=sqlite3.connect(self.db,timeout=10);c.execute("pragma synchronous=FULL");return c
 def apply_triage(self):
  t=triage()
  with self.lock,self.conn() as c:
   for h,v in c.execute("select sha,provenance from items").fetchall():
    p=json.loads(v)
    if p.get('tipo')=='catalogo autorizado':
     if h not in t['accepted']:
      why=t['rejected'].get(h,{}).get('reason') or t['pending'].get(h,{}).get('reason') or 'Triagem visual ainda não aprovada.'
      c.execute("insert into quarantine values(?,?,?,?) on conflict(sha) do update set reason=excluded.reason,updated=excluded.updated where quarantine.source='triage' and quarantine.reason is not excluded.reason",(h,why,'triage',time.time()))
     else:c.execute("delete from quarantine where sha=? and source='triage'",(h,))
    elif str(p.get('relative_name','')).startswith('qa-folder/'):
     c.execute("insert or ignore into quarantine values(?,?,?,?)",(h,'Captura de teste isolado, não referência externa validada.','qa',time.time()))
 def quarantine(self,h,remove,reason=''):
  with self.lock,self.conn() as c:
   x=c.execute("select state,provenance from items where sha=?",(h,)).fetchone()
   if not x:raise ValueError('item not found')
   if remove:
    if x[0]=='running':raise ValueError('pause first')
    c.execute("insert or replace into quarantine values(?,?,?,?)",(h,reason[:180] or 'Remoção solicitada pelo titular','manual',time.time()))
   else:
    if json.loads(x[1]).get('tipo')=='catalogo autorizado' and h not in triage()['accepted']:raise ValueError('triagem não aprovada')
    c.execute("delete from quarantine where sha=?",(h,))
   c.execute("insert into audit(sha,action,detail,updated) values(?,?,?,?)",(h,'quarantine' if remove else 'restore',reason[:180],time.time()))
 def mark_region(self,h,kind,idx,state):
  if kind not in ('ocr','regions','ota_outline') or state not in ('reviewed','unreviewed'):raise ValueError('feedback')
  with self.lock,self.conn() as c:
   x=c.execute("select result from items where sha=? and state='done' and not exists(select 1 from quarantine q where q.sha=items.sha)",(h,)).fetchone()
   if not x or not x[0] or not str(idx).isdigit() or int(idx)>=len(json.loads(x[0]).get(kind,[]) or []):raise ValueError('region')
   c.execute("insert or replace into region_feedback values(?,?,?,?,?)",(h,kind,str(idx),state,time.time()))
 def import_image(self,name,raw):
  if not raw or len(raw)>20_000_000 or Path(name).suffix.lower() not in ('.png','.jpg','.jpeg','.webp','.bmp','.tif','.tiff'):raise ValueError('tipo ou tamanho')
  with Image.open(io.BytesIO(raw)) as im:
   if im.format not in ('PNG','JPEG','WEBP','BMP','TIFF') or im.width*im.height>12_000_000 or min(im.size)<64:raise ValueError('formato/dimensoes')
   fmt=im.format;im.verify()
  h=hashlib.sha256(raw).hexdigest()
  with self.lock,self.conn() as c:
   if c.execute("select 1 from items where sha=?",(h,)).fetchone():return {'sha':h,'duplicate':True}
   d=self.base/'imports';d.mkdir(exist_ok=True);p=d/(h+{'PNG':'.png','JPEG':'.jpg','WEBP':'.webp','BMP':'.bmp','TIFF':'.tiff'}[fmt])
   if not p.exists():
    with p.open('xb') as f:f.write(raw)
   assert sha(p)==h
   prov={'tipo':'pasta escolhida pelo titular','licenca':'autorizacao local declarada na selecao','titulo':Path(name).name,'relative_name':name[:240]}
   c.execute("insert into items values(?,?,?,'pending',null,null,'hypothesis',?)",(h,str(p),json.dumps(prov,ensure_ascii=False),time.time()))
  return {'sha':h,'duplicate':False}
 def register_source_board(self,raw,h,domain,name):return register_source_board(self,raw,h,domain,name)
 def source_boards_summary(self):return source_boards_summary(self)
 def register_ocr_representation(self,h,target,basis):return register_ocr_rep(self,h,target,basis)
 def preview(self,h,max_size):
  with self.lock,self.conn() as c:
   row=c.execute("select path from items where sha=?",(h,)).fetchone()
  if not row:raise ValueError('not found')
  p=Path(row[0]);raw=p.read_bytes()
  if hashlib.sha256(raw).hexdigest()!=h:raise ValueError('source changed')
  with Image.open(io.BytesIO(raw)) as im:
   im=im.convert('RGB');im.thumbnail((max_size,max_size));buf=io.BytesIO();im.save(buf,'PNG')
  return buf.getvalue()

 def refresh(self):
  self.apply_triage()
  with self.lock,self.conn() as c:
   for p,s,v in catalog():
    c.execute("insert or ignore into items values(?,?,?,'pending',null,null,'hypothesis',?)",(s,str(p),json.dumps(v,ensure_ascii=False),time.time()))
 def start(self):
  with self.lock:
   if self.t and self.t.is_alive():return
   self.stop.clear()
   with self.conn() as c:
    ids=[r[0] for r in c.execute("select sha from items where state='pending' and not exists(select 1 from quarantine q where q.sha=items.sha)")]
    if ids and not self.batch_id:
     self.batch_id=c.execute("insert into scans(started) values(?)",(time.time(),)).lastrowid
     c.executemany("insert into scan_items values(?,?)",[(self.batch_id,x) for x in ids])
   self.t=threading.Thread(target=self.work,daemon=True);self.t.start()
 def pause(self):self.watch=False;self.stop.set()
 def set_watch(self,enabled):
  if type(enabled) is not bool:raise ValueError('watch')
  self.watch=enabled
  if enabled:self.start()
  else:self.pause()
 def work(self):
  while not self.stop.is_set():
   with self.lock,self.conn() as c:
    row=c.execute("select sha,path from items where state='pending' and not exists(select 1 from quarantine q where q.sha=items.sha) order by updated limit 1").fetchone()
    if row is not None:c.execute("update items set state='running' where sha=?",(row[0],));self.stage='OTA + OCROTA / OCR'
   if row is None:
    if not self.watch:break
    self.stage='watching'
    if self.stop.wait(30):break
    self.refresh();continue
   try:
    p=Path(row[1])
    if sha(p)!=row[0]:raise ValueError('origem modificada')
    with self.lock,self.conn() as c:
     ck=c.execute("select step,partial from checkpoints where sha=?",(row[0],)).fetchone()
     self.progress={'sha':row[0],'step':ck[0] if ck else 0,'partial':json.loads(ck[1]) if ck else {}}
    def mark(n,part):
     with self.lock,self.conn() as c:
      self.progress={'sha':row[0],'step':n,'partial':{**self.progress.get('partial',{}),**part}}
      c.execute("insert or replace into checkpoints values(?,?,?,?)",(row[0],n,json.dumps(self.progress['partial'],ensure_ascii=False,allow_nan=False),time.time()))
     if self.stop.is_set():raise PauseCheckpoint()
    rep=load_ocr_rep(self,row[0],p)
    r=extract(p,mark,self.progress,rep)
    if self.progress['step']<6:r["factories"]=derive(r,row[0]);mark(6,{"factories":r["factories"]})
    with self.lock,self.conn() as c:
     c.execute("update items set state='done',result=?,error=null,updated=? where sha=?",(json.dumps(r,ensure_ascii=False,allow_nan=False),time.time(),row[0]))
     c.execute("delete from checkpoints where sha=?",(row[0],))
   except PauseCheckpoint:
    with self.lock,self.conn() as c:c.execute("update items set state='pending' where sha=?",(row[0],))
   except Exception as e:
    with self.lock,self.conn() as c:c.execute("update items set state='error',error=?,updated=? where sha=?",(type(e).__name__+': '+str(e)[:250],time.time(),row[0]))
  self.stage='paused' if self.stop.is_set() else 'idle'
  if not self.stop.is_set() and self.batch_id:
   with self.lock,self.conn() as c:
    rows=c.execute("select state,result from items join scan_items using(sha) where scan=?",(self.batch_id,)).fetchall()
    done=sum(t=='done' for t,_ in rows);err=sum(t=='error' for t,_ in rows)
    points=sum(len(v.get('ocr',[]))+len(v.get('regions',[]))+len(v.get('palette',[])) for t,r in rows if t=='done' and r for v in [json.loads(r)])
    c.execute("update scans set finished=?,done=?,errors=?,points=? where id=?",(time.time(),done,err,points,self.batch_id))
   self.batch_id=None
 def retry_foreground_error(self,h,expected_error,checkpoint_sha):
  # Explicit recovery of a previously observed OTA abstention, never rerun stochastic detector or erase the negative.
  if expected_error!='ValueError: Insufficient foreground':raise ValueError('retry scope')
  if not isinstance(h,str) or len(h)!=64 or not isinstance(checkpoint_sha,str) or len(checkpoint_sha)!=64:raise ValueError('retry SHA')
  with self.lock,self.conn() as c:
   if self.t and self.t.is_alive():raise ValueError('pause first')
   row=c.execute("select path,state,error,review from items where sha=? and not exists(select 1 from quarantine q where q.sha=items.sha)",(h,)).fetchone()
   if not row or row[1]!='error' or row[2]!=expected_error or row[3]!='hypothesis':raise ValueError('retry state or evidence changed')
   ck=c.execute('select step,partial,updated from checkpoints where sha=?',(h,)).fetchone()
   if not ck or ck[0]!=1 or hashlib.sha256(ck[1].encode('utf8')).hexdigest()!=checkpoint_sha:raise ValueError('retry checkpoint changed')
   if sha(Path(row[0]))!=h:raise ValueError('source changed')
   part=json.loads(ck[1]);prior={'error':row[2],'checkpoint_step':ck[0],'checkpoint_sha':checkpoint_sha,'checkpoint_partial':part,'checkpoint_updated':ck[2]}
   nextpart={**part,'ota':None,'ota_status':'abstained','ota_reason':'Insufficient foreground','ota_outline':[],'ota_recovery':{'prior_native_error':row[2],'prior_checkpoint_sha':checkpoint_sha,'mode':'resume_after_recorded_abstention_not_replay'}}
   c.execute("update checkpoints set step=2,partial=?,updated=? where sha=?",(json.dumps(nextpart,ensure_ascii=False,allow_nan=False),time.time(),h))
   c.execute("update items set state='pending',error=null,updated=? where sha=?",(time.time(),h))
   c.execute("insert into audit(sha,action,detail,updated) values(?,?,?,?)",(h,'retry_foreground_abstention',json.dumps(prior,ensure_ascii=False,allow_nan=False),time.time()))
  return {'sha':h,'state':'pending','resume_step':2,'ota_status':'abstained','negative_preserved':True,'worker_started':False}
 def review(self,sha,state):
  if state not in ('confirmed','rejected','hypothesis'):raise ValueError('review')
  with self.lock,self.conn() as c:
   if c.execute("update items set review=? where sha=? and state='done' and not exists(select 1 from quarantine q where q.sha=items.sha)",(state,sha)).rowcount!=1:raise ValueError('not done')
 def status(self):
  with self.lock,self.conn() as c:
   l=[];qu={h:{'reason':why,'source':src} for h,why,src in c.execute("select sha,reason,source from quarantine")};ck={h:{'step':n,'partial':json.loads(v)} for h,n,v in c.execute("select sha,step,partial from checkpoints")};fb={}
   for h,k,i,t in c.execute("select sha,kind,idx,state from region_feedback"):fb.setdefault(h,{})[k+':'+i]=t
   for s,p,pv,st,res,err,rv in c.execute("select sha,path,provenance,state,result,error,review from items order by updated"):
    r=json.loads(res) if res else None
    l.append({'sha':s,'file':Path(p).name,'provenance':json.loads(pv),'state':st,'error':err,'review':rv,'result':r,'quarantine':qu.get(s),'checkpoint':ck.get(s),'feedback':fb.get(s,{})})
   scans=[dict(zip(['id','started','finished','done','errors','points'],r)) for r in c.execute("select * from scans order by id desc limit 30")]
   active=[i for i in l if not i['quarantine']];return {'quarantined':len(qu),'progress':self.progress if any(i['state']=='running' for i in active) else {},'scans':scans,'stage':self.stage,'watch':self.watch,'active':bool(self.t and self.t.is_alive()),'paused':self.stop.is_set(),'counts':{k:sum(i['state']==k for i in active) for k in ['pending','running','done','error']},'confirmed':sum(i['review']=='confirmed' for i in active),'items':l}



