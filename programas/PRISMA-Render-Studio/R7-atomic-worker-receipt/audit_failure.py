"""R7: new native silent-render ticket and injected worker contract faults.
No external media, approval, installation, or modification of original cache.
Synthetic fault tests reuse new fixture bytes, not fake actual native render counts.
"""
from pathlib import Path
import copy,hashlib,importlib.util,json,os,subprocess,sys,tempfile,time
root=Path(__file__).resolve().parent
def digest(x):return hashlib.sha256(x).hexdigest()
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
os.environ.update(PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
def load(name,path):
  s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m
v=sys.argv[1]; m=load('r4_'+v,root/v/'R4/render_cache.py'); b=load('bridge_'+v,root/v/'origami_prisma_bridge.py')
base={'schema':'origami.prisma.preview/1','mode':'illustrative-preview','widths':[.78,.46,.69,.52,.38],'height':.67,'angles':[25,-27,13,-9],'palette':'ocean','crf':26}
checks={}
def ck(n,test,detail=None):checks[n]={'pass':bool(test),'detail':detail}
def call(cache,op,quota=None,**f):
  c=[sys.executable,'-B',str(root/v/'R5/mini_render.py'),'--cache-root',str(cache)]
  if quota is not None:c+=['--quota',str(quota)]
  p=subprocess.run(c,input=canon({'schema':'prisma.mini.request/1','op':op,**f}),capture_output=True,timeout=30)
  return json.loads(p.stdout)
with tempfile.TemporaryDirectory(dir=root,prefix='private-') as t:
  t=Path(t);os.chmod(t,0o700)
  live=t/'live';live.mkdir(mode=0o700); br=b.Bridge(live)
  first,data=br.render_preview(base); key=first['key']; native=first['render_receipt']; ck('new_R6_or_R7_native_render',first['state']=='candidate_created' and br.calls[0]['invocations']=={'encode':1,'probe':1,'decode':1} and native['audio_streams']==0 and native['decode_verified'] is True,{'key':key,'sha256':digest(data),'calls':br.calls})
  manifest=(br.cache/key/'manifest.json').read_bytes()
  assert digest(data)==native['sha256']
  # New case: a quota insufficient for any newly rendered output. Cache remains empty.
  small=t/'small';small.mkdir(mode=0o700)
  quota=call(small,'render',quota=100,ticket=b.prepare({**base,'palette':'amber'})['ticket'])
  ck('new_render_quota_cleanup',quota['error']=='QUOTA' and not any(small.iterdir()),quota)
  # Production CLI refuses tampered bytes instead of silently re-rendering.
  broken=t/'broken';broken.mkdir(mode=0o700); e=broken/key;e.mkdir()
  (e/'manifest.json').write_bytes(manifest);(e/'output.mp4').write_bytes(data[:-1]+bytes([data[-1]^1]))
  rr=call(broken,'render',ticket=b.prepare(base)['ticket'])
  ck('corrupt_output_no_reencode',rr.get('error')=='CORRUPT' and rr['invocations']['encode']==0,rr)
  # Drop synthetic fault into worker contract at R4 boundary. Existing R6 validates after
  # publishing; R7 must fail before materializing an invalid stage or durable key.
  ticket=b.prepare(base)['ticket']
  def receipt_error(kind,k):
    r=copy.deepcopy(native);r['plan_sha256']=k
    if kind=='wrong_frames':r['frames']=99
    if kind=='missing_sha':del r['sha256']
    if kind=='boolean_audio':r['audio_streams']=False
    if kind=='wrong_codec':r['video_codec']='vp9'
    if kind=='wrong_key':r['plan_sha256']='0'*64
    if kind=='nonfinite_duration':r['duration_seconds']=float('inf')
    if kind=='type_size':r['size_bytes']=float(len(data))
    return r
  class FaultRenderer:
    def __init__(self,path): self.identity=copy.deepcopy(json.loads(manifest)['identity']['renderer'])
    def close(self):pass
    def render(self,cfg,k):return data,receipt_error(kind,k)
  fault_details=[]
  for kind in ('wrong_frames','missing_sha','boolean_audio','wrong_codec','wrong_key','nonfinite_duration','type_size'):
    temp=t/('fault-'+kind);temp.mkdir(mode=0o700)
    with m.Gateway(temp,renderer_class=FaultRenderer) as gw:
      expected=gw.identity(ticket)[0];caught=None
      try:gw.render_or_reuse(ticket)
      except Exception as ex:caught=type(ex).__name__
      left=sorted(p.name for p in temp.iterdir())
    try:
      retry=call(temp,'render',ticket=ticket)
      recovered=retry['ok'] and retry['state']=='candidate_created' and retry['invocations']=={'encode':1,'probe':1,'decode':1}
    except Exception as ex:retry={'exception':type(ex).__name__};recovered=False
    result={'fault':kind,'error':caught,'left_before_retry':left,'retry_state':retry.get('state'),'retry_error':retry.get('error'),'retry_invocations':retry.get('invocations')}
    ck(kind,caught=='Corrupt' and left==[] and recovered,result);fault_details.append(result)
  # Source hash difference leads to distinct cache key and legacy entry remains readable R7.
  ck('primary_asset_unchanged',digest((br.cache/key/'output.mp4').read_bytes())==digest(data) and (br.cache/key/'manifest.json').read_bytes()==manifest)
  report={'variant':v,'checks':checks,'passed':sum(x['pass'] for x in checks.values()),'total':len(checks),'scope':'actual native subprocess on synthetic silent fixture and separately injected worker fault tests; no production approval, no external media, no graphical faithful renderer'}
  if v=='source':
    # Copy only new synthetic receipt and bytes to a separately scoped temporary fixture;
    # candidate script reads it later without re-encoding as legacy compatibility test.
    (root/'native-r6-fixture-manifest.json').write_bytes(manifest)
    (root/'native-r6-fixture-output.mp4').write_bytes(data)
  elif v=='candidate':
    old=(root/'native-r6-fixture-manifest.json').read_bytes();old_data=(root/'native-r6-fixture-output.mp4').read_bytes()
    old_key=json.loads(old)['key']; old_cache=t/'old';old_cache.mkdir(mode=0o700);old_entry=old_cache/old_key;old_entry.mkdir()
    (old_entry/'manifest.json').write_bytes(old);(old_entry/'output.mp4').write_bytes(old_data)
    r=call(old_cache,'status',key=old_key)
    ck('legacy_r6_readable_new_gateway_distinct_key',old_key!=key and r['ok'] and r['state']=='candidate' and r['receipt']['sha256']==digest(old_data) and r['invocations']=={'encode':0,'probe':0,'decode':0}, {'old_key':old_key,'new_key':key,'response':r})
    report['passed']=sum(x['pass'] for x in checks.values());report['total']=len(checks)
  (root/(v+'-proof.json')).write_text(json.dumps(report,indent=2)+'\n')
  print(v,report['passed'],report['total'], json.dumps({n:x for n,x in checks.items() if not x['pass']}))
