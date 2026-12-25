from pathlib import Path
import importlib.util,sys,tempfile,os,json,subprocess,hashlib,base64
ROOT=Path(__file__).resolve().parent; OLD=ROOT/'baseline'; NEW=ROOT/'candidate'
def load(p):
 s=importlib.util.spec_from_file_location('gateway',p/'R4/render_cache.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def bridge(p):
 s=importlib.util.spec_from_file_location('bridge',p/'origami_prisma_bridge.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def raw(v):return json.dumps(v,separators=(',',':')).encode()
def sha(v):return hashlib.sha256(v).hexdigest()
def ticket(m,seed):
 src={'shape':'tile','seed':seed,'palette':'amber'}
 return {'schema':'prisma.silent-render-ticket/1','program':'prisma-demo','source':src,'source_sha256':m.digest(src),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':27}}
def call(p,c,op,**kw):
 res=subprocess.run([sys.executable,'-B',str(p/'R5/mini_render.py'),'--cache-root',str(c)],input=raw({'schema':'prisma.mini.request/1','op':op,**kw}),capture_output=True,timeout=30);return json.loads(res.stdout)
if len(sys.argv)>1:
 p=Path(sys.argv[1]);path=Path(sys.argv[2]);v=load(p)
 with v.Gateway(path) as gw:
  key=gw.identity(ticket(v,147))[0]
  with gw.claim(key,limit=.2):
   with gw._lock_directory(path/'.quota-lock',limit=.2):
    print(key,flush=True);sys.stdin.read()
 sys.exit(0)
checks={}
def ck(n,test,**details):checks[n]={'pass':bool(test),**details}
def holder(p,path):
 proc=subprocess.Popen([sys.executable,'-B',__file__,str(p),str(path)],stdout=subprocess.PIPE,stdin=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 key=proc.stdout.readline().strip();assert len(key)==64,(key,proc.stderr.read());return proc,key
def lock_result(g,path):
 try:
  with g._lock_directory(path,limit=.15):return 'acquired'
 except Exception as e:return type(e).__name__
with tempfile.TemporaryDirectory(prefix='prisma-lock-') as tmp:
 tmp=Path(tmp); v=load(OLD);new=load(NEW)
 baseline=tmp/'baseline';baseline.mkdir(mode=0o700); proc,key=holder(OLD,baseline);proc.kill();rc=proc.wait(timeout=5)
 with v.Gateway(baseline) as gw:
  result=[lock_result(gw,baseline/('.lock-'+key)),lock_result(gw,baseline/'.quota-lock')]
 ck('baseline_R7_sigkill_leaves_both_locks_pending',rc==-9 and result==['Pending','Pending'],results=result,exit=rc)
 cache=tmp/'candidate';cache.mkdir(mode=0o700);proc,key=holder(NEW,cache); lp=cache/('.lock-'+key);inode=lp.stat().st_ino
 with new.Gateway(cache) as gw:
  result=[lock_result(gw,lp),lock_result(gw,cache/'.quota-lock')]
 ck('candidate_live_writer_not_bypassed',result==['Pending','Pending'],results=result)
 proc.kill();rc=proc.wait(timeout=5)
 other=call(NEW,cache,'render',ticket=ticket(new,148));same=call(NEW,cache,'render',ticket=ticket(new,147))
 for name,r in [('other',other),('same',same)]:ck('candidate_real_native_render_after_crash_'+name,rc==-9 and r['state']=='candidate_created' and r['invocations']=={'encode':1,'probe':1,'decode':1} and r['receipt']['audio_streams']==0 and r['receipt']['decode_verified'] is True,result=r)
 hit=call(NEW,cache,'render',ticket=ticket(new,147));ck('candidate_hit_no_reencode_and_persistent_inode',hit['state']=='candidate_reused' and hit['invocations']=={'encode':0,'probe':0,'decode':0} and hit['receipt']['sha256']==same['receipt']['sha256'] and lp.stat().st_ino==inode,result=hit)
 with new.Gateway(cache) as gw:
  u=gw.usage();n=sum(p.stat().st_size for e in cache.iterdir() if len(e.name)==64 for p in e.iterdir());ck('lock_metadata_excluded_from_logical_quota',u['entries']==2 and u['logical_bytes']==n and lp.stat().st_size==0,usage=u)
 # Legacy reads remain intact when cache has no abandoned lock directories.
 old=tmp/'old';old.mkdir(mode=0o700);first=call(OLD,old,'render',ticket=ticket(v,149));ack=call(NEW,old,'status',key=first['key']);ck('R7_receipt_readable_no_reencode',ack['ok'] and ack['state']=='candidate' and ack['receipt']['sha256']==first['receipt']['sha256'] and ack['invocations']=={'encode':0,'probe':0,'decode':0},result=ack)
 for kind in ('legacy_directory','nonempty_file','symlink','hardlink'):
  t=tmp/kind;t.mkdir(mode=0o700);l=t/'.quota-lock';target=tmp/(kind+'-target')
  if kind=='legacy_directory':l.mkdir(mode=0o700)
  elif kind=='nonempty_file':l.write_bytes(b'x');l.chmod(0o600)
  else:
   target.write_bytes(b'');target.chmod(0o600)
   if kind=='symlink':l.symlink_to(target)
   else:os.link(target,l)
  with new.Gateway(t) as gw:result=lock_result(gw,l)
  ck(kind+'_refused_and_preserved',result=='Corrupt' and l.exists(),result=result)
 t=tmp/'stage';t.mkdir(mode=0o700);(t/'.stage-residue').mkdir();(t/'.stage-residue/evidence').write_bytes(b'partial');r=call(NEW,t,'render',ticket=ticket(new,150));ck('unknown_partial_stage_still_fail_closed',r['error']=='CORRUPT' and r['invocations']['encode']==0 and (t/'.stage-residue/evidence').read_bytes()==b'partial',result=r)
 t=tmp/'origami';t.mkdir(mode=0o700); b=bridge(NEW).Bridge(t); req={'schema':'origami.prisma.preview/1','mode':'illustrative-preview','widths':[.71,.35,.46,.52],'height':.63,'angles':[22,-37,12],'palette':'amber','crf':27}; r,d=b.render_preview(req);r2,d2=b.render_preview(req);ck('origami_bridge_native_preview_and_reuse',r['state']=='candidate_created' and r2['state']=='candidate_reused' and sha(d)==sha(d2) and b.calls[0]['invocations']=={'encode':1,'probe':1,'decode':1} and b.calls[2]['invocations']=={'encode':0,'probe':0,'decode':0},states=[r['state'],r2['state']],calls=b.calls)
 report={'passed':sum(x['pass'] for x in checks.values()),'total':len(checks),'checks':checks,'scope':'Linux POSIX flock; isolated synthetic silent media, crash before stage; no production approval, no Windows claims'};(ROOT/'proof.json').write_text(json.dumps(report,indent=2)+'\n');print(report['passed'],report['total']);print({n:v for n,v in checks.items() if not v['pass']})
