from pathlib import Path
import importlib.util,sys,tempfile,os,json,subprocess,hashlib
ROOT=Path(__file__).resolve().parent;OLD=ROOT/'baseline';NEW=ROOT/'candidate'
def load(p,name='gateway'):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def sha(b):return hashlib.sha256(b).hexdigest()
def ticket(m,seed=161):
 s={'shape':'ribbon','seed':seed,'palette':'ocean'};return {'schema':'prisma.silent-render-ticket/1','program':'prisma-demo','source':s,'source_sha256':m.digest(s),'params':{'width':320,'height':180,'fps':12,'seconds':2,'crf':27}}
def call(p,c,op,quota=None,**kw):
 cmd=[sys.executable,'-B',str(p/'R5/mini_render.py'),'--cache-root',str(c)];cmd+=[] if quota is None else ['--quota',str(quota)]
 q=subprocess.run(cmd,input=json.dumps({'schema':'prisma.mini.request/1','op':op,**kw}).encode(),capture_output=True,timeout=40);return json.loads(q.stdout)
if len(sys.argv)>1:
 p,c,phase=Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3];m=load(p/'R4/render_cache.py')
 orig=m.write_new; fs=m.fsync_dir
 def stop(stage):
  print(str(stage),flush=True);sys.stdin.read()
 def w(path,data):
  orig(path,data)
  if path.name=='output.mp4' and phase=='partial':stop(path.parent)
 def f(path):
  fs(path)
  if path.name.startswith('.stage-') and phase=='complete':stop(path)
 m.write_new=w;m.fsync_dir=f
 with m.Gateway(c) as g:g.render_or_reuse(json.loads(sys.argv[4]) if len(sys.argv)>4 else ticket(m))
 sys.exit(0)
checks={}
def ck(n,x,**d):checks[n]={'pass':bool(x),**d}
def crash(p,c,phase,t=None):
 c.mkdir(mode=0o700,exist_ok=True);q=subprocess.Popen([sys.executable,'-B',__file__,str(p),str(c),phase]+([json.dumps(t)] if t else []),stdout=subprocess.PIPE,stdin=subprocess.PIPE,stderr=subprocess.PIPE,text=True);line=q.stdout.readline().strip();assert line,q.stderr.read();stage=Path(line);assert stage.is_dir();files={x.name:x.read_bytes() for x in stage.iterdir()};q.kill();assert q.wait(timeout=5)==-9;return stage,files
with tempfile.TemporaryDirectory(prefix='prisma-stage-') as tmp:
 t=Path(tmp);old=load(OLD/'R4/render_cache.py');new=load(NEW/'R4/render_cache.py');a=ticket(new);o=ticket(old)
 for phase in ('partial','complete'):
  c=t/('old-'+phase);stage,files=crash(OLD,c,phase);r=call(OLD,c,'render',ticket=o);ck('R8_'+phase+'_blocked',r.get('error')=='CORRUPT' and r['invocations']['encode']==0 and all((stage/n).read_bytes()==d for n,d in files.items()),error=r.get('error'))
 c=t/'complete';stage,files=crash(NEW,c,'complete');r=call(NEW,c,'render',ticket=a);k=r.get('key');dest=c/k if k else c/'not-found';ck('R9_valid_stage_atomically_recovered',r.get('state')=='candidate_recovered' and r['invocations']=={'encode':0,'probe':0,'decode':0} and not stage.exists() and all((dest/n).read_bytes()==d for n,d in files.items()),result=r,original_sha256=sha(files['output.mp4']))
 hit=call(NEW,c,'render',ticket=a);ck('R9_recovered_key_reused_without_encode',hit['state']=='candidate_reused' and hit['receipt']==r['receipt'] and hit['invocations']=={'encode':0,'probe':0,'decode':0},result=hit)
 s=call(NEW,c,'read-approved',key=k);ck('recovered_is_not_implicitly_approved',s.get('error')=='PENDING',result=s)
 c=t/'partial';stage,files=crash(NEW,c,'partial');r=call(NEW,c,'render',ticket=a);q=c/stage.name.replace('.stage-','.quarantine-',1);ck('R9_partial_quarantined_retry_real_render',r.get('state')=='candidate_created' and r['invocations']=={'encode':1,'probe':1,'decode':1} and q.is_dir() and all((q/n).read_bytes()==d for n,d in files.items()) and not stage.exists(),result=r)
 with new.Gateway(c) as gw:
  u=gw.usage();actual=sum(x.stat().st_size for d in c.iterdir() if d.is_dir() for x in d.iterdir());ck('R9_quarantine_counts_quota',u['logical_bytes']==actual and u['entries']==1,usage=u)
 c=t/'tampered';stage,files=crash(NEW,c,'complete');bad=files['output.mp4'][:-1]+bytes([files['output.mp4'][-1]^1]);(stage/'output.mp4').write_bytes(bad);r=call(NEW,c,'render',ticket=a);q=c/stage.name.replace('.stage-','.quarantine-',1);ck('R9_tampered_stage_not_reused',r.get('state')=='candidate_created' and r['invocations']['encode']==1 and (q/'output.mp4').read_bytes()==bad,result=r)
 c=t/'quota';stage,files=crash(NEW,c,'complete');r=call(NEW,c,'render',ticket=a,quota=10);ck('quota_no_promotion_no_deletion',r.get('error')=='QUOTA' and stage.is_dir() and all((stage/n).read_bytes()==d for n,d in files.items()),result=r)
 c=t/'duplicate';stage,files=crash(NEW,c,'complete');other=stage.with_name(stage.name[:-16]+'0'*16);other.mkdir(mode=0o700);[(other/n).write_bytes(d) for n,d in files.items()];r=call(NEW,c,'render',ticket=a);ck('ambiguous_duplicate_stage_refused_no_overwrite',r.get('error')=='CORRUPT' and stage.exists() and other.exists(),result=r)
 c=t/'unsafe';stage,files=crash(NEW,c,'partial');target=t/'target';target.write_bytes(b'not cache');(stage/'manifest.json').symlink_to(target);r=call(NEW,c,'render',ticket=a);ck('stage_symlink_refused_and_preserved',r.get('error')=='CORRUPT' and (stage/'manifest.json').is_symlink() and target.read_bytes()==b'not cache',result=r)
 c=t/'old-readable';c.mkdir(mode=0o700);r=call(OLD,c,'render',ticket=o);read=call(NEW,c,'status',key=r['key']);ck('R8_legacy_committed_entry_readable',read['ok'] and read['receipt']==r['receipt'] and read['invocations']=={'encode':0,'probe':0,'decode':0},result=read)
 c=t/'origami';c.mkdir(mode=0o700);b=load(NEW/'origami_prisma_bridge.py','bridge').Bridge(c);req={'schema':'origami.prisma.preview/1','mode':'illustrative-preview','widths':[.74,.34,.42,.56],'height':.65,'angles':[29,-31,17],'palette':'amber','crf':28};r,d=b.render_preview(req);r2,d2=b.render_preview(req);ck('origami_bridge_new_silent_preview_and_reuse',r['state']=='candidate_created' and r2['state']=='candidate_reused' and d==d2 and b.calls[2]['invocations']=={'encode':0,'probe':0,'decode':0},calls=b.calls)
 c=t/'origami-recovery';c.mkdir(mode=0o700);bridge=load(NEW/'origami_prisma_bridge.py','bridge_recovery');b=bridge.Bridge(c);prep=bridge.prepare(req);b.bind(prep);stage,files=crash(NEW,b.cache,'complete',prep['ticket']);r,d=b.render_preview(req);ck('origami_bridge_recovers_real_interrupted_stage',r['state']=='candidate_recovered' and r['rendered'] is False and r['approved'] is False and d==files['output.mp4'] and b.calls[0]['invocations']=={'encode':0,'probe':0,'decode':0},calls=b.calls)
 c=t/'existing-dest';c.mkdir(mode=0o700);src=c/'src';dest=c/'dest';src.mkdir();dest.mkdir();(src/'evidence').write_bytes(b'new');(dest/'evidence').write_bytes(b'existing');failed=False
 try:new.rename_no_replace(src,dest)
 except OSError:failed=True
 ck('atomic_rename_rejects_existing_destination',failed and (src/'evidence').read_bytes()==b'new' and (dest/'evidence').read_bytes()==b'existing')
report={'passed':sum(v['pass'] for v in checks.values()),'total':len(checks),'checks':checks,'scope':'Linux actual SIGKILL after native encode and output or full stage fsync; test hooks choose crash location, no simulated results; isolated silent author-owned synthetic media.'};(ROOT/'proof.json').write_text(json.dumps(report,indent=2)+'\n');print(report['passed'],report['total']);print({k:v for k,v in checks.items() if not v['pass']})
