import base64,hashlib,io,importlib.util,json,re,secrets,threading,time,zipfile,shutil,stat
from pathlib import Path
from PIL import Image,ImageSequence
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
canon=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
pin=P/'prisma'/'R4'/'render_cache.py'
assert sha(pin.read_bytes())=='ebf5d4fcf653df5cf4aeef1c017a3a7f3502b8d0e95747995bf349cf25f70bad'
spec=importlib.util.spec_from_file_location('r4',pin);r4=importlib.util.module_from_spec(spec);spec.loader.exec_module(r4);r3=r4.r3
KEY=re.compile(r'[a-f0-9]{64}\Z'); ID=re.compile(r'[a-z0-9_]{1,80}\Z')
def validate(m):
 if type(m) is not dict or set(m)!={'schema','clips'} or m['schema']!='prisma.rgba-sequence-library/1' or type(m['clips']) is not list or not 1<=len(m['clips'])<=100:raise ValueError('envelope')
 ids=set();seqs=set()
 for c in m['clips']:
  if type(c) is not dict or set(c)!={'id','frames'} or type(c['id']) is not str or not ID.fullmatch(c['id']) or c['id'] in ids:raise ValueError('id')
  ids.add(c['id']);f=c['frames']
  if type(f) is not list or not 1<=len(f)<=16:raise ValueError('frames')
  for x in f:
   if type(x) is not dict or set(x)!={'sha256','duration_ms'} or type(x['sha256']) is not str or not KEY.fullmatch(x['sha256']) or type(x['duration_ms']) is not int or not 10<=x['duration_ms']<=2000 or x['duration_ms']%10:raise ValueError('frame/duration')
  if sum(x['duration_ms'] for x in f)>10000:raise ValueError('duration sum')
  q=tuple(x['sha256'] for x in f)
  if q in seqs:raise ValueError('duplicate visual sequence')
  seqs.add(q)
 return m
def strict(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d
def load_frame(h,bank):
 if type(h) is not str or not KEY.fullmatch(h):raise ValueError('frame path forbidden')
 f=bank/(h+'.png')
 if f.is_symlink() or not f.is_file() or f.stat().st_size>400000:raise ValueError('frame missing or oversized')
 b=f.read_bytes()
 if sha(b)!=h:raise ValueError('digest mismatch')
 im=Image.open(io.BytesIO(b))
 if im.format!='PNG' or im.mode!='RGBA' or im.n_frames!=1 or not 1<=im.width<=256 or not 1<=im.height<=256:raise ValueError('image limits')
 im.load();return b
def decoded(b):
 im=Image.open(io.BytesIO(b));out=[]
 for f in ImageSequence.Iterator(im):
  rgba=f.convert('RGBA');out.append((rgba.tobytes(),round(f.info['duration']),rgba.size,rgba.getbbox(),rgba.getchannel('A').getextrema()))
 return out
def compare(b,raw,durations):
 d=decoded(b)
 expected=[]
 for f,t in zip(raw,durations):
  a=Image.open(io.BytesIO(f));expected.append((a.tobytes(),t,a.size,a.getbbox(),a.getchannel('A').getextrema()))
 if d!=expected:raise ValueError('output decode mismatch')
 return {'frames':len(d),'duration_ms':sum(durations),'rgba_exact':True,'alpha_exact':True,'bbox_exact':True}
class Candidate(r3.RenderQueue):
 def _encode(self,j):
  c=j['config'];folder=self.root/j['id']/'attempt-1';folder.mkdir(parents=True,exist_ok=False)
  raw=c['frames'];dur=c['durations'];lines=['ffconcat version 1.0']
  for i,b in enumerate(raw):
   name=f'frame{i:03d}.png';(folder/name).write_bytes(b);lines.extend([f"file '{name}'",'option framerate 100',f'duration {dur[i]/1000:.3f}'])
  listing=folder/'sequence.ffconcat';listing.write_text('\n'.join(lines)+'\n',encoding='ascii');out=folder/'output.apng'
  self._process(j,[self.ff,'-hide_banner','-loglevel','error','-nostdin','-n','-progress','pipe:1','-f','concat','-safe','0','-i',str(listing),'-fps_mode','vfr','-an','-c:v','apng','-pix_fmt','rgba','-plays','0','-final_delay',str(dur[-1])+'/1000','-threads','1','-f','apng',str(out)])
  receipt=compare(out.read_bytes(),raw,dur)
  m=json.loads(r3.run_capture([self.fp,'-v','error','-count_frames','-show_streams','-of','json',str(out)]))
  assert len(m['streams'])==1 and m['streams'][0]['codec_type']=='video' and int(m['streams'][0]['nb_read_frames'])==len(raw)
  receipt.update(sha256=sha(out.read_bytes()),bytes=out.stat().st_size,codec=m['streams'][0]['codec_name'],audio_streams=0)
  self._check(j)
  with self.lock:j['receipt']=receipt;self._terminal(j,'done')
 def submit_rgba(self,frames,durations,key):
  jid=secrets.token_hex(12);cfg={'frames':frames,'durations':durations,'seconds':sum(durations)/1000}
  j={'id':jid,'state':'queued','progress':0,'attempt':1,'config':cfg,'plan_sha256':key,'receipt':None,'error':None,'history':[],'cancel':threading.Event()}
  with self.lock:
   # library sequentially drains completed jobs; no unbounded memory or repeated IDs
   self.jobs={k:v for k,v in self.jobs.items() if v['state'] not in ('done','error','cancelled')}
   self.jobs[jid]=j;self.work.put((jid,1))
  deadline=time.monotonic()+45
  while time.monotonic()<deadline:
   with self.lock:
    if j['state']=='done':return self.root/jid/'attempt-1'/'output.apng',j['receipt']
    if j['state'] in ('error','cancelled'):raise RuntimeError(j['error'])
   time.sleep(.03)
  self.cancel(jid);raise RuntimeError('timeout')
def render(cache,queue,c,bank,quota):
 frames=c['frames'];raw=[load_frame(f['sha256'],bank) for f in frames];dur=[f['duration_ms'] for f in frames]
 if len({Image.open(io.BytesIO(b)).size for b in raw})!=1:raise ValueError('size mismatch')
 key=sha(canon({'frames':frames,'codec':'apng','renderer':sha(Path(__file__).read_bytes()),'ffmpeg':r3.sha(Path(queue.ff))}))
 out=cache/(key+'.apng');receipt=cache/(key+'.json')
 if out.exists() or receipt.exists():
  if out.is_symlink() or receipt.is_symlink() or not out.is_file() or not receipt.is_file():raise ValueError('incomplete cache')
  b=out.read_bytes();r=json.loads(receipt.read_bytes());
  if r.get('sha256')!=sha(b) or r.get('audio_streams')!=0:raise ValueError('cache receipt mismatch')
  compare(b,raw,dur);return key,r,True
 if sum(f.stat().st_size for f in cache.iterdir() if f.is_file()) + 4_000_000 > quota:raise ValueError('quota preflight')
 src,r=queue.submit_rgba(raw,dur,key);b=src.read_bytes();assert 0<len(b)<=4_000_000
 if sum(f.stat().st_size for f in cache.iterdir() if f.is_file())+len(b)+len(canon(r))>quota:raise ValueError('quota')
 with out.open('xb') as f:f.write(b)
 with receipt.open('xb') as f:f.write(canon(r))
 if sha(out.read_bytes())!=r['sha256']:raise ValueError('cache output hash mismatch')
 return key,r,False
if __name__=='__main__':
 import copy
 manifest=P/'manifest.json';b=manifest.read_bytes();assert len(b)<250_000;m=validate(json.loads(b,object_pairs_hook=strict))
 negatives=[]
 def reject(name,fn):
  try:fn()
  except (ValueError,AssertionError,FileNotFoundError):negatives.append(name);return
  raise AssertionError('not rejected: '+name)
 for name,mut in [('path',lambda x:x['clips'][0]['frames'][0].update(sha256='../secret')),('negative_duration',lambda x:x['clips'][0]['frames'][0].update(duration_ms=-10)),('extra_field',lambda x:x['clips'][0].update(path='file')),('duplicate_id',lambda x:x['clips'].append(copy.deepcopy(x['clips'][0]))),('too_many_frames',lambda x:x['clips'][0].update(frames=x['clips'][0]['frames']*17)),('duplicate_visual',lambda x:x['clips'].append(dict(id='duplicate_visual',frames=x['clips'][0]['frames']))) ]:
  bad=copy.deepcopy(m);mut(bad);reject(name,lambda:validate(bad))
 reject('duplicate_json',lambda:json.loads('{"schema":1,"schema":2}',object_pairs_hook=strict))
 reject('unknown_digest',lambda:load_frame('0'*64,P/'frames'))
 cache=P/'cache';cache.mkdir(mode=0o700,exist_ok=False);q=Candidate(P/'prisma-work',fixture_fn=lambda *x:None);results=[]
 try:
  reject('quota_preflight',lambda:render(cache,q,m['clips'][0],P/'frames',1024))
  for c in m['clips']:
   try:
    k,r,hit=render(cache,q,c,P/'frames',128*1024*1024);results.append({'id':c['id'],'key':k,'cache_hit':hit,'receipt':r});print(c['id'],r['frames'],r['duration_ms'],flush=True)
   except Exception as e:results.append({'id':c['id'],'error':str(e)[-300:]});print('FAIL',c['id'],str(e)[-100:],flush=True)
  k,r,hit=render(cache,q,m['clips'][0],P/'frames',128*1024*1024);assert hit
 finally:q.close()
 # Exact original R4 legacy renderer, real FFmpeg regression; no audio.
 regression=[];native=r4.SilentRenderer(P/'legacy-work')
 try:
  for shape in ('tile','ribbon'):
   s={'shape':shape,'seed':7,'palette':'ocean'};t={'schema':'prisma.silent-render-ticket/1','program':'prisma-demo','source':s,'source_sha256':r4.digest(s),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':23}}
   b,r=native.render(r4.validated_ticket(t),r4.digest(t));assert r['audio_streams']==0 and r['frames']==12 and sha(b)==r['sha256'];regression.append({'shape':shape,'receipt':r})
 finally:native.close()
 proof={'scope':'isolated PRISMA candidate actual R3 RenderQueue worker and native FFmpeg/ffprobe, R4 legacy unchanged; no production change','results':results,'negatives':negatives,'verified_cache_hit':hit,'regression_native':regression}
 (P/'prisma-proof.json').write_text(json.dumps(proof,indent=2),encoding='utf8')
 print('SUMMARY',json.dumps({'rendered':sum('receipt' in x for x in results),'failed':sum('error' in x for x in results),'negatives':len(negatives),'cache_hit':hit,'legacy_regressions':len(regression)}),flush=True)
