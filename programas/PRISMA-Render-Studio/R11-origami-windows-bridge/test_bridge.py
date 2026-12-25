"""Actual ORIGAMI fold -> R10 PRISMA preview and interruption recovery on NTFS/POSIX.
No media fixture substitution. Test hook only pauses a real stage after its native render.
"""
import os
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
import importlib.util,json,platform,queue,shutil,subprocess,sys,tempfile,threading
from pathlib import Path
import bridge
def load_gateway():
    s=importlib.util.spec_from_file_location('actual_gateway',bridge.RUNTIME/'R4/render_cache.py')
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
GW=load_gateway()
REQ={'schema':'origami.prisma.preview/1','mode':'illustrative-preview','widths':[.82,.37,.59,.48],'height':.61,'angles':[21,-36,13],'palette':'ocean','crf':29}
ZERO={'encode':0,'probe':0,'decode':0}
ONE={'encode':1,'probe':1,'decode':1}
def child(root):
    b=bridge.Bridge(root);p=bridge.prepare(REQ);b.bind(p)
    old=GW.fsync_dir
    def checkpoint(path):
        old(path)
        if path.name.startswith('.stage-'):
            print(str(path),flush=True)
            sys.stdin.read()
    GW.fsync_dir=checkpoint
    with GW.Gateway(b.cache) as g:g.render_or_reuse(p['ticket'])
def new_root(parent,name):
    p=parent/name
    if GW.win is not None:GW.win.create_private_directory(p)
    else:p.mkdir(mode=0o700)
    return p
def private_fixture(td):
    p=Path(td).absolute()/'private'
    if GW.win is None:p.mkdir(mode=0o700);return p
    # Temporary runner parent may have inherited trustees. Create only our
    # fixture's explicit protected ACL below it; production checks unchanged.
    w=GW.win;w.local_parent(p);user=w.current_sid();desc=w.P()
    if not w.sddl('O:'+user+'D:P(A;OICI;FA;;;'+user+')(A;OICI;FA;;;SY)(A;OICI;FA;;;BA)',1,w.C.byref(desc),None):raise w.failure()
    try:
        attrs=w.SA(w.C.sizeof(w.SA),desc,False)
        if not w.create_dir(str(p),w.C.byref(attrs)):raise w.failure()
    finally:w.free(desc)
    w.private(p,protected=True)
    return p
def denied(thunk,code):
    try:thunk()
    except bridge.Refusal as e:return e.code==code
    return False
def kill_stage(root):
    p=subprocess.Popen([sys.executable,'-B',__file__,'--child',str(root)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    q=queue.Queue();threading.Thread(target=lambda:q.put(p.stdout.readline().strip()),daemon=True).start()
    try:
        line=q.get(timeout=90)
        if not line:raise RuntimeError('Child stopped: '+p.stderr.read())
        stage=Path(line);assert stage.is_dir()
        files={x.name:x.read_bytes() for x in stage.iterdir()}
        assert set(files)=={'output.mp4','manifest.json'}
    finally:
        if p.poll() is None:p.kill()
        p.communicate(timeout=10)
    assert p.returncode!=0
    return stage,files
checks={}
def ck(name,value,**detail):
    checks[name]={'pass':bool(value),**detail}
    print(name, bool(value), flush=True)
def verify():
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):raise RuntimeError('Native FFmpeg/ffprobe required')
    bridge.pin_check()
    orig=bridge.prepare(REQ)
    with tempfile.TemporaryDirectory(prefix='prisma-bridge-r11-') as td:
        p=private_fixture(td);b=bridge.Bridge(new_root(p,'normal'))
        r,raw=b.render_preview(REQ);s,raw2=b.render_preview(REQ)
        ck('native_fold_and_cli_review',r['state']=='candidate_created' and r['native_source']['geometry_sha256']==orig['geometry_sha256'] and r['native_source']['native_panel_count']==4 and r['native_source']['native_vertices']==10 and r['review_only'] and not r['approved'] and not r['faithful_geometry'] and r['render_receipt']['decode_verified'] and r['render_receipt']['audio_streams']==0 and b.calls[0]['invocations']==ONE,geometry=orig['geometry_sha256'],native_errors=orig['native_geometry_errors'],output=r['preview_sha256'],invocations=b.calls[0]['invocations'])
        ck('repeat_same_request_identical_cached_output',s['state']=='candidate_reused' and s['key']==r['key'] and raw2==raw and b.calls[2]['invocations']==ZERO,invocations=b.calls[2]['invocations'])
        independent=bridge.Bridge(b.root);t,raw3=independent.render_preview(REQ)
        ck('fresh_adapter_reuses_same_committed_bytes',t['state']=='candidate_reused' and raw3==raw and independent.calls[0]['invocations']==ZERO)
        d=independent.cli('read-approved',key=r['key'])
        ck('review_never_becomes_automatic_approval',not d['ok'] and d['error']=='PENDING')
        f=bridge.Bridge(new_root(p,'faithful'));r0,d0=f.render_preview({**REQ,'mode':'faithful-geometry'})
        ck('faithful_geometry_refused_before_any_render',r0['state']=='blocked_geometry_unsupported' and d0 is None and not f.calls and not f.binding.exists() and not f.cache.exists())
        root=new_root(p,'recovery');stage,files=kill_stage(root);b=bridge.Bridge(root)
        rr,data=b.render_preview(REQ);dest=b.cache/rr['key']
        ck('native_interrupted_origami_stage_recovered_without_render',rr['state']=='candidate_recovered' and not rr['rendered'] and not rr['approved'] and data==files['output.mp4'] and not stage.exists() and all((dest/n).read_bytes()==d for n,d in files.items()) and b.calls[0]['invocations']==ZERO,output=bridge.sha(data),invocations=b.calls[0]['invocations'],termination='TerminateProcess' if os.name=='nt' else 'SIGKILL')
        rrr,data2=b.render_preview(REQ)
        ck('recovered_bridge_cache_hit',rrr['state']=='candidate_reused' and data==data2 and b.calls[2]['invocations']==ZERO)
        f=bridge.Bridge(new_root(p,'collision'));f.bind(orig)
        # Find a true collision from different native fold inputs, not a forged
        # descriptor; deterministic bounded enumeration, no rendering.
        peers={}
        collision=None
        for i in range(257):
            req={**REQ,'height':round(.3+i*.004,3)}
            pre=bridge.prepare(req)
            h=pre['descriptor_sha256']
            if h in peers and peers[h][1]['geometry_sha256']!=pre['geometry_sha256']:
                collision=(peers[h],(req,pre));break
            peers[h]=(req,pre)
        assert collision
        (a,pa),(c,pc)=collision
        f=bridge.Bridge(new_root(p,'native-collision'));f.bind(pa);path=f.binding/(pa['descriptor_sha256']+'.json');before=path.read_bytes()
        ck('actual_distinct_folds_same_seed_never_alias',denied(lambda:f.render_preview(c),'DESCRIPTOR_COLLISION_OR_BINDING_MISMATCH') and path.read_bytes()==before and not f.calls and not f.cache.exists(),descriptor=pa['descriptor_sha256'],geometry_pair=[pa['geometry_sha256'],pc['geometry_sha256']],native_proposals=len(peers)+1)
        # Same valid binding bytes but linked to an additional persistent file.
        f=bridge.Bridge(new_root(p,'linked'));f.bind(orig);path=f.binding/(orig['descriptor_sha256']+'.json');external=f.root/'external.json';os.link(path,external)
        ck('binding_hardlink_refused_preserved',denied(lambda:f.render_preview(REQ),'DESCRIPTOR_COLLISION_OR_BINDING_MISMATCH') and path.read_bytes()==external.read_bytes() and path.stat().st_nlink==2 and not f.calls and not f.cache.exists())
        if os.name=='nt':
            b.win.private(b.binding,protected=True)
            b.win.private(b.binding/(orig['descriptor_sha256']+'.json'))
            ck('windows_binding_directory_and_file_acl_verified',True)
            unsafe=p/'inherited';unsafe.mkdir()
            ck('unprotected_root_refused',denied(lambda:bridge.Bridge(unsafe),'PRIVATE_ROOT_REQUIRED') and not (unsafe/'bindings').exists())
            f=bridge.Bridge(new_root(p,'junction'));target=new_root(p,'outside');(target/'sentinel').write_bytes(b'unchanged')
            j=subprocess.run(['cmd','/d','/c','mklink','/J',str(f.binding),str(target)],capture_output=True,text=True)
            if j.returncode:raise RuntimeError(j.stderr)
            try:ck('binding_junction_refused_no_target_mutation',denied(lambda:f.render_preview(REQ),'BINDING_SCOPE') and list(target.iterdir())==[target/'sentinel'] and (target/'sentinel').read_bytes()==b'unchanged' and not f.calls)
            finally:f.binding.rmdir()
    import numpy,scipy
    result={'platform':platform.system(),'version':platform.release(),'python':platform.python_version(),'numpy':numpy.__version__,'scipy':scipy.__version__,'pins':bridge.PINS,'passed':sum(x['pass'] for x in checks.values()),'total':len(checks),'checks':checks,'scope':'Native motor and real silent illustrative PRISMA preview only. Geometry computed per bridge call, not zero solver calls. Process termination, not power loss.'}
    print('PROOF_JSON='+json.dumps(result,sort_keys=True),flush=True)
    if result['passed']!=result['total']:raise SystemExit(1)
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--child':child(Path(sys.argv[2]))
    else:verify()
