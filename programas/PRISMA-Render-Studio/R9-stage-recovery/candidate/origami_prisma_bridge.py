"""ORIGAMI native fold -> R5 review-only illustrative synthetic preview.
Not a faithful geometry renderer. Trusted local caller; no API server, media, or approval operation.
"""
import base64, hashlib, importlib.util, json, math, os, re, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PINS={'ORIGAMI/nerael_origami_v04.py':'d7d10642785bad4eb5602c3ccef3a5f348c2e21c64f3be1e159a20d3ddd92f03','R3/local_render.py':'18622067fc3b5f30c410c1854adad5ca2003485c1e320f4a4b7012d80f191a03','R4/render_cache.py':'626fa515df6de3a85f6ad792e1dd9554c52feaed971ebf46dd3035f9bb8c67de','R5/mini_render.py':'4e3e247e9042c911b71b63bdfb6e3a979281e037e31873ff4fa57952c53965ad'}
KEY=re.compile(r'[0-9a-f]{64}\Z')
def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf8')
def digest(v):return hashlib.sha256(canonical(v)).hexdigest()
def sha(v):return hashlib.sha256(v).hexdigest()
def exact(v,keys):return type(v) is dict and set(v)==set(keys.split())
def num(x,lo,hi):return type(x) in (float,int) and math.isfinite(x) and lo<=x<=hi
def pin_check():
 for name,h in PINS.items():
  if sha((ROOT/name).read_bytes())!=h:raise ValueError('SOURCE_PIN_MISMATCH')
def motor():
 name='origami_native_pinned';p=ROOT/'ORIGAMI/nerael_origami_v04.py'
 if name in sys.modules:return sys.modules[name]
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);sys.modules[name]=m
 s.loader.exec_module(m);return m
class Refusal(Exception):
 def __init__(self,code):super().__init__(code);self.code=code
def prepare(request):
 if not exact(request,'schema mode widths height angles palette crf') or request['schema']!='origami.prisma.preview/1' or request['mode'] not in ('faithful-geometry','illustrative-preview') or request['palette'] not in ('ocean','amber') or type(request['crf']) is not int or not 18<=request['crf']<=32:raise Refusal('INVALID_REQUEST')
 w,a,h=request['widths'],request['angles'],request['height']
 if type(w) is not list or not 2<=len(w)<=8 or not all(num(x,.1,2) for x in w) or type(a) is not list or len(a)!=len(w)-1 or any(not num(x,-170,170) for x in a) or not num(h,.1,2):raise Refusal('INVALID_GEOMETRY')
 pin_check();m=motor()
 f=m.Faixa(tuple(w),h);v=f.coordenadas(a);errors=f.erros_geometricos(v);collision=f.colisao_aproximada(v);fold=f.exportar_fold(a,dobrado=True)
 if max(errors.values())>1e-8 or collision:raise Refusal('GEOMETRY_NOT_ELIGIBLE')
 source={'schema':'origami.native.fold/1','motor_sha256':PINS['ORIGAMI/nerael_origami_v04.py'],'fold':fold}
 full_sha=digest(source)
 descriptor={'shape':'ribbon','seed':int(full_sha[:2],16),'palette':request['palette']}
 ticket={'schema':'prisma.silent-render-ticket/1','program':'origami-demo','source':descriptor,'source_sha256':digest(descriptor),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':request['crf']}}
 return {'mode':request['mode'],'geometry_sha256':full_sha,'native_panel_count':len(w),'native_vertices':len(fold['vertices_coords']),'native_geometry_errors':errors,'descriptor_sha256':ticket['source_sha256'],'ticket':ticket}
class Bridge:
 def __init__(self,private_root):
  self.root=Path(private_root).resolve()
  if not self.root.is_dir() or self.root.is_symlink() or self.root.stat().st_mode&0o077:raise Refusal('PRIVATE_ROOT_REQUIRED')
  self.binding=self.root/'bindings';self.cache=self.root/'prisma-cache';self.calls=[]
 def bind(self,p):
  # The R4 seed has only 256 values, not sufficient provenance. Never silently alias two
  # geometries within this trusted private adapter. Atomic no-clobber binding, fail closed on partial.
  self.binding.mkdir(mode=0o700,exist_ok=True)
  if self.binding.is_symlink() or self.binding.stat().st_mode&0o077:raise Refusal('BINDING_SCOPE')
  path=self.binding/(p['descriptor_sha256']+'.json')
  body={'schema':'origami.prisma.descriptor-binding/1','geometry_sha256':p['geometry_sha256'],'descriptor_sha256':p['descriptor_sha256'],'program':'origami-demo'}
  raw=canonical(body)
  try:
   fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
   with os.fdopen(fd,'wb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
  except FileExistsError:
   if path.is_symlink() or not path.is_file() or path.stat().st_size!=len(raw) or path.read_bytes()!=raw:raise Refusal('DESCRIPTOR_COLLISION_OR_BINDING_MISMATCH')
 def cli(self,op,**fields):
  if op not in ('render','status','read-candidate','read-approved'):raise Refusal('OPERATION_NOT_ALLOWED')
  request={'schema':'prisma.mini.request/1','op':op,**fields}
  env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'}
  p=subprocess.run([sys.executable,'-B',str(ROOT/'R5/mini_render.py'),'--cache-root',str(self.cache)],input=canonical(request),capture_output=True,timeout=20,env=env)
  if p.returncode not in (0,2) or len(p.stdout)>6_000_000:raise Refusal('MINI_PROCESS_FAILED')
  try:r=json.loads(p.stdout)
  except ValueError:raise Refusal('MINI_RESPONSE_INVALID') from None
  if r.get('schema')!='prisma.mini.response/1' or r.get('op')!=op or r.get('ok')!=(p.returncode==0):raise Refusal('MINI_RESPONSE_INVALID')
  self.calls.append({'op':op,'state':r.get('state'),'error':r.get('error'),'invocations':r.get('invocations'),'native_setup':r.get('native_setup')})
  return r
 def render_preview(self,request):
  p=prepare(request)
  if p['mode']=='faithful-geometry':return {'state':'blocked_geometry_unsupported','rendered':False,'review_only':True,'approved':False,'geometry_sha256':p['geometry_sha256'],'native_panel_count':p['native_panel_count']},None
  self.bind(p)
  r=self.cli('render',ticket=p['ticket'])
  if not r['ok'] or r.get('state') not in ('candidate_created','candidate_reused','candidate_recovered'):raise Refusal('REVIEW_CANDIDATE_REQUIRED')
  key=r.get('key');receipt=r.get('receipt',{})
  if not isinstance(key,str) or not KEY.fullmatch(key) or receipt.get('plan_sha256')!=key or receipt.get('audio_streams')!=0 or receipt.get('decode_verified') is not True or receipt.get('frames')!=12 or receipt.get('width')!=320 or receipt.get('height')!=180 or receipt.get('video_codec')!='h264':raise Refusal('NATIVE_RECEIPT_INVALID')
  out=self.cli('read-candidate',key=key)
  if not out['ok'] or out.get('state')!='review_only' or out.get('key')!=key or out.get('mime')!='video/mp4':raise Refusal('READBACK_INVALID')
  try:b=base64.b64decode(out['content_base64'],validate=True)
  except (KeyError,ValueError):raise Refusal('READBACK_INVALID') from None
  if len(b)!=out['size_bytes'] or len(b)!=receipt['size_bytes'] or sha(b)!=out['sha256'] or sha(b)!=receipt['sha256']:raise Refusal('READBACK_DIGEST_MISMATCH')
  return {'schema':'origami.prisma.preview-receipt/1','state':r['state'],'rendered':r['state']=='candidate_created','review_only':True,'approved':False,'faithful_geometry':False,'native_source':{k:p[k] for k in ('geometry_sha256','native_panel_count','native_vertices','native_geometry_errors','descriptor_sha256')},'key':key,'render_receipt':receipt,'preview_sha256':sha(b),'preview_size':len(b)},b

