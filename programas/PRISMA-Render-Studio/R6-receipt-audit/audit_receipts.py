"""Novel metadata mutations through the actual R5 CLI; no rendering or audio/media playback."""
from pathlib import Path
import copy, hashlib, json, os, subprocess, tempfile, sys
root=Path(__file__).resolve().parent
source=root.parent/'prisma-origami-r5-adapter/QA-session/prisma-cache/55e3a0716006c41cfabf175dea663b3f058dac790f4ebbdb0f9e3b140f13054b'
original=(source/'manifest.json').read_bytes()
manifest=json.loads(original)
video=(source/'output.mp4').read_bytes()
def canon(x):
 return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()
def digest(s):
 return hashlib.sha256(s if isinstance(s,bytes) else canon(s)).hexdigest()
assert digest(video)==manifest['receipt']['sha256']
assert digest(manifest['identity'])==manifest['key']
def change(field,val):
 return lambda m:m['receipt'].__setitem__(field,val)
def identity(field,val):
 return lambda m:m['identity'].__setitem__(field,val)
def param(field,val):
 return lambda m:m['identity']['params'].__setitem__(field,val)
mutations=[
 ('positive_legacy_unchanged',None,'valid'),
 ('frames_mismatch',change('frames',99),'corrupt'),
 ('width_mismatch',change('width',720),'corrupt'),
 ('height_bool',change('height',True),'corrupt'),
 ('fps_mismatch',change('fps',24),'corrupt'),
 ('codec_wrong',change('video_codec','unknown'),'corrupt'),
 ('duration_mismatch',change('duration_seconds',1.9),'corrupt'),
 ('audio_streams_bool',change('audio_streams',False),'corrupt'),
 ('attempt_bool',change('attempt',True),'corrupt'),
 ('elapsed_negative',change('elapsed_seconds',-1),'corrupt'),
 ('size_float',change('size_bytes',float(len(video))),'corrupt'),
 ('receipt_unknown_field',change('not_a_contract_field',2),'corrupt'),
 ('receipt_id_malformed',change('id','bad-id'),'corrupt'),
 ('receipt_schema_mismatch',change('schema','other'),'corrupt'),
 ('receipt_sha_mismatch',change('sha256','0'*64),'corrupt'),
 ('receipt_field_missing',lambda m:m['receipt'].pop('frames'),'corrupt'),
 ('unknown_program_identity',identity('program','unknown'),'corrupt'),
 ('shape_parameter_missing',lambda m:m['identity']['params'].pop('crf'),'corrupt'),
 ('fractional_param',param('crf',23.5),'corrupt'),
 ('invalid_renderer_pin',lambda m:m['identity']['renderer'].__setitem__('ffmpeg_binary_sha256','invalid'),'corrupt'),
 ('renderer_version_mismatch',lambda m:m['identity']['renderer'].__setitem__('version','unknown'),'corrupt'),
 ('identity_schema_mismatch',identity('schema','other'),'corrupt'),
 ('duplicate_json_key','duplicate','corrupt'),
 ('nonfinite_json','nonfinite','corrupt')]
def run_variant(which):
 output=[]
 for label,mut,expect in mutations:
  doc=copy.deepcopy(manifest)
  if callable(mut): mut(doc)
  # Retag the key only for tests where identity itself malformed. This tests validity, not integrity.
  key=digest(doc['identity']);doc['key']=key;doc['receipt']['plan_sha256']=key
  raw=canon(doc)
  if mut=='duplicate':raw=raw.replace(b'"frames":12',b'"frames":999,"frames":12',1)
  if mut=='nonfinite':raw=raw.replace(b'"elapsed_seconds":'+canon(doc['receipt']['elapsed_seconds']),b'"elapsed_seconds":1e999',1)
  with tempfile.TemporaryDirectory(dir=root,prefix='cache-fixture-') as t:
   cache=Path(t);entry=cache/key;entry.mkdir(mode=0o700)
   (entry/'manifest.json').write_bytes(raw)
   (entry/'output.mp4').write_bytes(video)
   # Only status/read-candidate operations: no render/approve.
   for op in ('status','read-candidate'):
    p=subprocess.run([sys.executable,'-B',str(root/which/'R5/mini_render.py'),'--cache-root',str(cache)],input=canon({'schema':'prisma.mini.request/1','op':op,'key':key}),capture_output=True,timeout=20,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1'})
    try:o=json.loads(p.stdout)
    except (ValueError,UnicodeError):
     output.append({'case':label,'op':op,'expected':expect,'pass':False,'state':None,'error':'UNSTRUCTURED_PROCESS_FAILURE','returncode':p.returncode,'stderr_sha256':digest(p.stderr),'invocations':None})
     continue
    ok=o['ok'];assert o['invocations']=={'encode':0,'probe':0,'decode':0}
    success=(ok and o.get('state')==('candidate' if op=='status' else 'review_only')) if expect=='valid' else (not ok and o.get('error')=='CORRUPT')
    output.append({'case':label,'op':op,'expected':expect,'pass':success,'state':o.get('state'),'error':o.get('error'),'returncode':p.returncode,'invocations':o['invocations']})
 return output
def main():
 w=sys.argv[1];results=run_variant(w)
 report={'variant':w,'original_cache_key':manifest['key'],'original_manifest_sha256':digest(original),'original_output_sha256':digest(video),'results':results,'passed':sum(x['pass'] for x in results),'total':len(results),'false_accepts':sum(x['expected']=='corrupt' and x['state'] is not None for x in results)}
 (root/(w+'-receipt.json')).write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps({k:v for k,v in report.items() if k!='results'}))
if __name__=='__main__':main()
