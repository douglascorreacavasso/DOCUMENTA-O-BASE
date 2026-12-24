"""Distinct negative tests: no gateway/process setup and no new cache on rejected input."""
import hashlib,json,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CACHE=ROOT/'qa-refusal-fresh'
assert not CACHE.exists()
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
d={'shape':'tile','seed':197,'palette':'ocean'}
t={'schema':'prisma.silent-render-ticket/1','program':'prisma-demo','source':d,'source_sha256':hashlib.sha256(canonical(d)).hexdigest(),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':22}}
r={'schema':'prisma.mini.request/1','op':'render','ticket':t}
cases={
 'url_in_source':{**r,'ticket':{**t,'source':{**d,'url':'https://example.invalid/fixture'}}},
 'cache_root_in_request':{**r,'cache_root':'/never-from-json'},
 'unknown_operation':{'schema':'prisma.mini.request/1','op':'exec'},
 'unknown_program':{**r,'ticket':{**t,'program':'unknown-demo'}},
 'source_wrong_type':{**r,'ticket':{**t,'source':'https://example.invalid/fixture'}},
}
checks={};start=time.monotonic()
for name,msg in cases.items():
 p=subprocess.run([sys.executable,'-B',str(ROOT/'mini_render.py'),'--cache-root',str(CACHE)],input=canonical(msg),capture_output=True,timeout=10)
 out=json.loads(p.stdout)
 checks[name]=p.returncode==2 and out['error']=='INVALID' and out['native_setup'] is False and out['invocations']=={'encode':0,'probe':0,'decode':0} and not CACHE.exists() and not p.stderr
assert all(checks.values())
proof={'schema':'prisma.mini.refusal.qa/1','checks':checks,'elapsed_seconds':round(time.monotonic()-start,6),'processes':len(cases),'cache_created':CACHE.exists(),'native_setup':0,'media_invocations':0}
(ROOT/'proof-refusal.json').write_text(json.dumps(proof,indent=2)+'\n',encoding='utf8')
print(json.dumps(proof))
