"""Independent new metadata holdout using a different previously rendered synthetic cache."""
from pathlib import Path
import base64, copy, hashlib, json, os, subprocess, tempfile, sys
root=Path(__file__).resolve().parent
source=root.parent/'prisma-origami-r5-adapter/QA-session/prisma-cache/b4de1af20c6f53238ca20cfd0e303ce72e29240a06af30322c1372088c151fb6'
original=(source/'manifest.json').read_bytes()
m0=json.loads(original); data=(source/'output.mp4').read_bytes()
def enc(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()
def digest(x):return hashlib.sha256(x if type(x)==bytes else enc(x)).hexdigest()
assert digest(data)==m0['receipt']['sha256']
assert digest(m0['identity'])==m0['key']
def receipt(f,v):return lambda m:m['receipt'].__setitem__(f,v)
def renderer(f,v):return lambda m:m['identity']['renderer'].__setitem__(f,v)
def param(f,v):return lambda m:m['identity']['params'].__setitem__(f,v)
cases=[
 ('other_original_exact_bytes',None,'valid'),
 ('duration_boolean',receipt('duration_seconds',True),'corrupt'),
 ('frames_float',receipt('frames',12.0),'corrupt'),
 ('size_negative',receipt('size_bytes',-len(data)),'corrupt'),
 ('receipt_id_length',receipt('id','a'*23),'corrupt'),
 ('renderer_unknown_member',renderer('plugin','custom'),'corrupt'),
 ('unsupported_gateway_valid_hash',renderer('gateway_source_sha256','1'*64),'corrupt'),
 ('wrong_parent_source_pin',renderer('r3_source_sha256','2'*64),'corrupt'),
 ('seconds_boolean',param('seconds',True),'corrupt'),
 ('params_unexpected_member',param('format','anything'),'corrupt'),
 ('duplicate_identity_schema','duplicate-id','corrupt'),
 ('json_nan_literal','nan','corrupt')]
which=sys.argv[1];results=[]
for name,mut,expected in cases:
 m=copy.deepcopy(m0)
 if callable(mut):mut(m)
 k=digest(m['identity']);m['key']=k;m['receipt']['plan_sha256']=k;raw=enc(m)
 if mut=='duplicate-id':raw=raw.replace(b'"schema":"prisma.cache-key/1"',b'"schema":"wrong","schema":"prisma.cache-key/1"',1)
 if mut=='nan':raw=raw.replace(b'"elapsed_seconds":'+enc(m['receipt']['elapsed_seconds']),b'"elapsed_seconds":NaN',1)
 with tempfile.TemporaryDirectory(dir=root,prefix='holdout-cache-') as t:
  cache=Path(t);entry=cache/k;entry.mkdir(mode=0o700)
  (entry/'manifest.json').write_bytes(raw);(entry/'output.mp4').write_bytes(data)
  for op in ('read-candidate','read-approved'):
   p=subprocess.run([sys.executable,'-B',str(root/which/'R5/mini_render.py'),'--cache-root',str(cache)],input=enc({'schema':'prisma.mini.request/1','op':op,'key':k}),capture_output=True,timeout=20,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
   try:o=json.loads(p.stdout)
   except ValueError:
    results.append({'case':name,'op':op,'expected':expected,'pass':False,'error':'UNSTRUCTURED_PROCESS_FAILURE','rc':p.returncode,'invocations':None});continue
   calls=o['invocations'];assert calls=={'encode':0,'probe':0,'decode':0}
   if expected=='valid' and op=='read-candidate':
    ok=o['ok'] is True and o.get('state')=='review_only' and base64.b64decode(o['content_base64'],validate=True)==data and o['sha256']==digest(data) and o['size_bytes']==len(data)
   elif expected=='valid':ok=o['ok'] is False and o.get('error')=='PENDING'
   else:ok=o['ok'] is False and o.get('error')=='CORRUPT'
   results.append({'case':name,'op':op,'expected':expected,'pass':ok,'returned_state':o.get('state'),'error':o.get('error'),'rc':p.returncode,'invocations':calls})
report={'case_set':'additional metadata mutations after patch; no tuning to outcomes','variant':which,'legacy_key':m0['key'],'original_manifest_sha256':digest(original),'original_output_sha256':digest(data),'passed':sum(x['pass'] for x in results),'total':len(results),'results':results}
(root/(which+'-holdout.json')).write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k!='results'}))
