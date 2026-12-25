"""New R10 native filesystem checks; fixture arm is explicitly NOT decoded media."""
import importlib.util, pathlib, tempfile, os, sys, json, subprocess, queue, threading, hashlib, shutil, platform
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NEW=ROOT/'candidate';OLD=ROOT.parent/'R9-stage-recovery'/'candidate'
def load(p,name='gw'):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
m=load(NEW/'R4/render_cache.py')
SILENT=bool(shutil.which('ffmpeg') and shutil.which('ffprobe'))
def ticket(seed=109):
    s={'shape':'tile','seed':seed,'palette':'amber'}
    return {'schema':'prisma.silent-render-ticket/1','program':'prisma-demo','source':s,'source_sha256':m.digest(s),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':31}}
class ProtocolFixture:
    # Used ONLY if native FFmpeg absent: exercises the actual Gateway and FS.
    # These bytes are not a video and never leave isolated temporary directories.
    def __init__(self,_):
        self.invocations={'fixture':0}
        self.identity={'version':'r4-silent-cache/1','r3_source_sha256':m.R3_SHA,'gateway_source_sha256':m.digest_bytes(Path(m.__file__).read_bytes()),**{k:m.digest(k+'-protocol-fixture') for k in ('ffmpeg_version_sha256','ffprobe_version_sha256','ffmpeg_binary_sha256','ffprobe_binary_sha256')}}
    def render(self,cfg,key):
        self.invocations['fixture']+=1;data=('not-a-video-fs-fixture:'+key).encode()
        return data,{'schema':'prisma.render-receipt/1','id':'0'*24,'attempt':1,'plan_sha256':key,'size_bytes':len(data),'sha256':m.digest_bytes(data),'duration_seconds':1.0,'video_codec':'h264','audio_streams':0,'width':320,'height':180,'fps':12,'frames':12,'decode_verified':True,'elapsed_seconds':0.0}
    def close(self):pass
def gateway(root,quota=m.DEFAULT_CACHE_BYTES):
    return m.Gateway(root,renderer_class=m.SilentRenderer if SILENT else ProtocolFixture,max_cache_bytes=quota)
def run(c,op,quota=None,**kw):
    if SILENT:
        cmd=[sys.executable,'-B',str(NEW/'R5/mini_render.py'),'--cache-root',str(c)]+([] if quota is None else ['--quota',str(quota)])
        p=subprocess.run(cmd,input=json.dumps({'schema':'prisma.mini.request/1','op':op,**kw}).encode(),capture_output=True,timeout=70)
        if p.returncode not in (0,2):raise RuntimeError(p.stderr.decode(errors='replace'))
        return json.loads(p.stdout)
    try:
        with gateway(c,quota or m.DEFAULT_CACHE_BYTES) as g:
            try:
                if op=='render':out=g.render_or_reuse(kw['ticket'])
                elif op=='read-approved':out={'size':len(g.approved_bytes(kw['key']))}
                elif op=='approve':out=g.approve(kw['key'],kw['output_sha256'],True)
                else:raise ValueError(op)
                return {'ok':True,'invocations':dict(g.renderer.invocations),**out}
            except (m.Corrupt,m.Pending,m.Quota) as e:return {'ok':False,'error':type(e).__name__.upper(),'invocations':dict(g.renderer.invocations)}
    except m.Corrupt:return {'ok':False,'error':'CORRUPT'}
def child(c,phase):
    def stop(stage):
        print(str(stage),flush=True);sys.stdin.read()
    if phase=='lock':
        with gateway(c) as g:
            with g.claim('e'*64):stop(c/('.lock-'+'e'*64))
        return
    ow=m.write_new;of=m.fsync_dir
    def w(path,data):
        ow(path,data)
        if phase=='partial' and path.name=='output.mp4':stop(path.parent)
    def f(path):
        of(path)
        if phase=='complete' and path.name.startswith('.stage-'):stop(path)
    m.write_new=w;m.fsync_dir=f
    with gateway(c) as g:g.render_or_reuse(ticket())
def launch(c,phase):
    p=subprocess.Popen([sys.executable,'-B',__file__,'--child',str(c),phase],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    q=queue.Queue()
    threading.Thread(target=lambda:q.put(p.stdout.readline().strip()),daemon=True).start()
    try:
        line=q.get(timeout=80)
        if not line:
            p.wait(timeout=10);raise RuntimeError('child stopped early: '+p.stderr.read())
        return p,Path(line)
    except BaseException:
        if p.poll() is None:p.kill()
        p.communicate(timeout=10);raise
def kill(p):
    p.kill();p.communicate(timeout=10)
    assert p.returncode!=0
def interrupted(c,phase):
    p,stage=launch(c,phase)
    try:
        assert stage.is_dir()
        files={x.name:x.read_bytes() for x in stage.iterdir()}
    finally:kill(p)
    return stage,files
def n_render(r):
    return r.get('invocations',{}).get('encode',r.get('invocations',{}).get('fixture',-1))
checks={}
def ck(name,predicate,**detail):
    checks[name]={'pass':bool(predicate),**detail}
    print(name,checks[name]['pass'],flush=True)
def verify():
    if '--require-render' in sys.argv and not SILENT:raise RuntimeError('Native FFmpeg/ffprobe unavailable')
    with tempfile.TemporaryDirectory(prefix='prisma-r10-') as td:
        tmp=Path(td).absolute()
        if os.name=='nt':
            # The runner's default Temp ACL may have extra inherited trustees.
            # Provision only our fresh test parent with an explicit protected DACL;
            # leave application root checks (including private parent) unchanged.
            w=m.win
            tmp=tmp/'private'
            w.local_parent(tmp)
            user=w.current_sid();desc=w.P()
            owner='O:'+user+'D:P(A;OICI;FA;;;'+user+')(A;OICI;FA;;;SY)(A;OICI;FA;;;BA)'
            if not w.sddl(owner,1,w.C.byref(desc),None):raise w.failure()
            try:
                attrs=w.SA(w.C.sizeof(w.SA),desc,False)
                if not w.create_dir(str(tmp),w.C.byref(attrs)):raise w.failure()
            finally:w.free(desc)
            w.private(tmp,protected=True)
            ck('test_parent_explicit_private_dacl',True)
            # Counterproof: do not accept a permissive existing parent and do
            # not modify it or create a cache under it.
            broad=tmp/'broad-parent';desc=w.P()
            if not w.sddl(owner+'(A;OICI;FR;;;WD)',1,w.C.byref(desc),None):raise w.failure()
            try:
                attrs=w.SA(w.C.sizeof(w.SA),desc,False)
                if not w.create_dir(str(broad),w.C.byref(attrs)):raise w.failure()
            finally:w.free(desc)
            refused=False
            try:
                with gateway(broad/'no-cache'):pass
            except m.Corrupt:refused=True
            ck('broad_parent_refused_without_creation',refused and not (broad/'no-cache').exists())
        c=tmp/'lock'
        p,l=launch(c,'lock')
        try:
            st=l.lstat();blocked=False
            with gateway(c) as g:
                try:
                    with g.claim('e'*64,limit=.12):pass
                except m.Pending:blocked=True
                ck('native_lock_excludes_second_process',blocked and st.st_size==0)
            if os.name=='nt':
                denied=False
                try:l.rename(l.with_name('wrong-move'))
                except OSError:denied=True
                ck('windows_live_handle_denies_rename',denied and l.exists())
        finally:kill(p)
        with gateway(c) as g:
            with g.claim('e'*64,limit=4):
                ck('lock_released_after_process_kill_same_file',l.lstat().st_ino==st.st_ino and l.stat().st_size==0)
        with gateway(c) as g:
            for name in ('empty','nonempty'):
                src=c/('src-'+name);dst=c/('dst-'+name);src.mkdir();dst.mkdir()
                (src/'proof').write_bytes(b'new')
                if name=='nonempty':(dst/'proof').write_bytes(b'old')
                failed=False
                try:m.rename_no_replace(src,dst)
                except OSError:failed=True
                ck('native_no_clobber_'+name,failed and (src/'proof').read_bytes()==b'new' and (list(dst.iterdir())==[] if name=='empty' else (dst/'proof').read_bytes()==b'old'))
        c=tmp/'complete';stage,files=interrupted(c,'complete')
        if os.name=='nt':
            m.win.private(stage,protected=True)
            for name in files:m.win.private(stage/name)
            ck('stage_protected_dacl_and_child_acls_verified',True)
        r=run(c,'render',ticket=ticket())
        dest=c/r.get('key','missing')
        ck('complete_stage_recovers_identical_bytes_zero_work',r.get('state')=='candidate_recovered' and n_render(r)==0 and not stage.exists() and all((dest/n).read_bytes()==d for n,d in files.items()),output_sha256=hashlib.sha256(files['output.mp4']).hexdigest(),invocations=r.get('invocations'))
        key=r['key'];r=run(c,'read-approved',key=key);ck('recovery_is_not_approval',r.get('error')=='PENDING')
        r=run(c,'render',ticket=ticket());ck('recovered_stage_reuses_zero_work',r.get('state')=='candidate_reused' and n_render(r)==0)
        a=run(c,'approve',key=key,output_sha256=r['receipt']['sha256'],confirmed=True)
        b=run(c,'read-approved',key=key);ck('explicit_digest_approval_after_recovery',a.get('state')=='approved' and b.get('ok') is True)
        c=tmp/'partial';stage,files=interrupted(c,'partial');r=run(c,'render',ticket=ticket());q=c/stage.name.replace('.stage-','.quarantine-',1)
        ck('partial_stage_retained_new_work_only',r.get('state')=='candidate_created' and n_render(r)==1 and all((q/n).read_bytes()==d for n,d in files.items()) and not stage.exists(),invocations=r.get('invocations'))
        with gateway(c) as g:
            u=g.usage();actual=sum(x.stat().st_size for d in c.iterdir() if d.is_dir() for x in d.iterdir())
            ck('quarantine_counts_in_quota',u['logical_bytes']==actual and u['entries']==1,usage=u)
        c=tmp/'hardlink';stage,files=interrupted(c,'partial')
        lock_path=c/('.lock-'+'c'*64);external=c/'external'
        external.write_bytes(b'')
        os.link(external,lock_path)
        with gateway(c) as g:
            rejected=False
            try:
                with g.claim('c'*64,limit=.1):pass
            except (m.Corrupt,OSError):rejected=True
            ck('hardlinked_lock_refused_preserved',rejected and lock_path.exists() and external.exists() and lock_path.stat().st_size==0 and lock_path.stat().st_nlink==2)
        c=tmp/'linked-stage';stage,files=interrupted(c,'partial')
        os.link(stage/'output.mp4',stage/'manifest.json')
        r=run(c,'render',ticket=ticket())
        ck('hardlinked_stage_refused_preserved',r.get('error')=='CORRUPT' and n_render(r)==0 and (stage/'output.mp4').read_bytes()==files['output.mp4'] and (stage/'manifest.json').stat().st_nlink==2)
        if os.name=='nt':
            c=tmp/'protected'
            with gateway(c) as g:
                m.win.private(c,protected=True)
                ck('protected_root_dacl_created_and_verified',True)
            unsafe=tmp/'unprotected';unsafe.mkdir()
            refused=False
            try:
                with gateway(unsafe):pass
            except m.Corrupt:refused=True
            ck('unprotected_existing_root_refused',refused and unsafe.exists())
            c=tmp/'reparse';stage,files=interrupted(c,'partial')
            target=tmp/'junction-target';target.mkdir();(target/'sentinel').write_bytes(b'untouched')
            # A directory junction requires no elevated symbolic-link privilege.
            rp=stage/'manifest.json'
            p=subprocess.run(['cmd','/d','/c','mklink','/J',str(rp),str(target)],capture_output=True,text=True)
            if p.returncode:raise RuntimeError('Unable to create isolated junction fixture')
            r=run(c,'render',ticket=ticket())
            ck('junction_stage_refused_preserved',r.get('error')=='CORRUPT' and n_render(r)==0 and rp.exists() and (target/'sentinel').read_bytes()==b'untouched')
            rp.rmdir() # remove only the isolated junction, never its target
        elif OLD.is_dir() and SILENT:
            c=tmp/'r9-read'
            req={'schema':'prisma.mini.request/1','op':'render','ticket':ticket(110)}
            p=subprocess.run([sys.executable,'-B',str(OLD/'R5/mini_render.py'),'--cache-root',str(c)],input=json.dumps(req).encode(),capture_output=True,timeout=60)
            old=json.loads(p.stdout);assert p.returncode==0
            req={'schema':'prisma.mini.request/1','op':'status','key':old['key']}
            p=subprocess.run([sys.executable,'-B',str(NEW/'R5/mini_render.py'),'--cache-root',str(c)],input=json.dumps(req).encode(),capture_output=True,timeout=60)
            new=json.loads(p.stdout);ck('r9_committed_entry_still_readable',new.get('receipt')==old['receipt'] and n_render(new)==0)
    result={'platform':platform.system(),'version':platform.release(),'python':platform.python_version(),'renderer':'native_ffmpeg' if SILENT else 'protocol_fixture_not_media','passed':sum(x['pass'] for x in checks.values()),'total':len(checks),'checks':checks,'scope':'Process termination only; no power-loss or network filesystem proof.'}
    print('PROOF_JSON='+json.dumps(result,sort_keys=True),flush=True)
    if result['passed']!=result['total']:raise SystemExit(1)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--child':child(Path(sys.argv[2]),sys.argv[3])
    else:verify()
