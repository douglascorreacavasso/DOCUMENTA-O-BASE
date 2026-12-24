#!/usr/bin/env python3
"""Fresh silent fixture tests. Does not execute R3's audio fixture."""
import os
os.sched_setaffinity(0,{min(os.sched_getaffinity(0))})
import copy, concurrent.futures, hashlib, json, tempfile, time
from pathlib import Path
from render_cache import Gateway,SilentRenderer,Corrupt,Pending,digest,digest_bytes
checks=[]
def ck(s,v):
    assert v,s
    checks.append(s)
def deny(fn,kind):
    try:fn()
    except kind:return True
    return False
def ticket(program='origami-demo',seed=7,crf=23,shape='tile',palette='ocean'):
    s={'shape':shape,'seed':seed,'palette':palette}
    return {'schema':'prisma.silent-render-ticket/1','program':program,'source':s,'source_sha256':digest(s),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':crf}}
class NextTestVersion(SilentRenderer):
    VERSION='r4-silent-cache/2-test-only'
start=time.monotonic()
with tempfile.TemporaryDirectory(prefix='prisma-r4-proof-') as temp:
    root=Path(temp)/'cache';t=ticket();r0=None;metrics={}
    with Gateway(root) as g:
        # Two logical requests, actual R3 worker renders once.
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            a,b=[f.result() for f in [pool.submit(g.render_or_reuse,t),pool.submit(g.render_or_reuse,t)]]
        states=sorted([a['state'],b['state']]);r0=a if a['state']=='candidate_created' else b
        key=r0['key'];h=r0['receipt']['sha256']
        ck('same-key concurrent dedupe',states==['candidate_created','candidate_reused'] and a['key']==b['key'])
        ck('one true encode/probe/decode',g.renderer.invocations=={'encode':1,'probe':1,'decode':1})
        ck('candidate not approved reuse',deny(lambda:g.approved_bytes(key),Pending))
        ck('explicit candidate preview hash matches',digest_bytes(g.candidate_bytes(key))==h)
        ck('no audio and verified decode',r0['receipt']['audio_streams']==0 and r0['receipt']['decode_verified'] is True and r0['receipt']['frames']==12)
        ck('unconfirmed approval refused',deny(lambda:g.approve(key,h),ValueError))
        ck('wrong approval digest refused',deny(lambda:g.approve(key,'f'*64,True),ValueError))
        ck('approval binds exact hash',g.approve(key,h,True)['state']=='approved')
        ck('approval idempotent',g.approve(key,h,True)['state']=='already_approved')
        before=dict(g.renderer.invocations);hit=g.render_or_reuse(t)
        ck('approved hit no subprocess rendering',hit['state']=='approved_hit' and before==g.renderer.invocations and digest_bytes(g.approved_bytes(key))==h)
        metrics['first']={'key':key,'output_sha256':h,'bytes':r0['receipt']['size_bytes'],'render_seconds':r0['receipt']['elapsed_seconds'],'gateway_seconds':r0['elapsed_seconds'],'native_invocations':before}
        metrics['hit']={'seconds':hit['elapsed_seconds'],'new_encode_probe_decode':{k:g.renderer.invocations[k]-before[k] for k in before}}
        bad=copy.deepcopy(t);bad['source']['seed']=8
        ck('source digest mismatch rejected',deny(lambda:g.render_or_reuse(bad),ValueError))
        changed=g.render_or_reuse(ticket(seed=8))
        ck('changed source must render and change hash',changed['key']!=key and changed['state']=='candidate_created' and changed['receipt']['sha256']!=h)
        params=g.render_or_reuse(ticket(crf=30))
        ck('changed params invalidates',params['key']!=key and params['state']=='candidate_created')
        other=g.render_or_reuse(ticket(program='cis-demo'))
        ck('program identity scopes cache',other['key']!=key and other['state']=='candidate_created')
        ck('new params/source/program caused three renders',g.renderer.invocations=={'encode':4,'probe':4,'decode':4})
        metrics['changed']=[{'case':'source','key':changed['key'],'bytes':changed['receipt']['size_bytes'],'sha256':changed['receipt']['sha256']},{'case':'params','key':params['key'],'bytes':params['receipt']['size_bytes'],'sha256':params['receipt']['sha256']},{'case':'program','key':other['key'],'bytes':other['receipt']['size_bytes'],'sha256':other['receipt']['sha256']}]
        bad=copy.deepcopy(t);bad['source']['path']='/tmp/forbidden-fixture'
        ck('arbitrary source path denied',deny(lambda:g.render_or_reuse(bad),ValueError))
        ck('no partial published dirs',not any(p.name.startswith('.stage-') or p.name.startswith('.lock-') for p in root.iterdir()))
    # Restart same native version: permitted initialization version probes, no new encode/probe/decode work.
    with Gateway(root) as g:
        z=g.render_or_reuse(t)
        ck('restart approved cache hit',z['state']=='approved_hit' and digest_bytes(g.approved_bytes(key))==h)
        ck('restart zero new rendering calls',all(v==0 for v in g.renderer.invocations.values()))
        metrics['restart_hit']={'seconds':z['elapsed_seconds'],'new_encode_probe_decode':dict(g.renderer.invocations),'version_probe_initialization':True}
        p=root/key/'output.mp4';data=p.read_bytes();p.write_bytes(data[:-1]+bytes([data[-1]^1]))
        ck('corrupted cache bytes fail closed',deny(lambda:g.render_or_reuse(t),Corrupt) and deny(lambda:g.approved_bytes(key),Corrupt))
        ck('corruption never regenerates',all(v==0 for v in g.renderer.invocations.values()))
        # On a different candidate, tamper only the internal manifest.
        manifest=root/params['key']/'manifest.json';m=json.loads(manifest.read_bytes());m['key']='0'*64;manifest.write_text(json.dumps(m))
        ck('corrupted manifest refused',deny(lambda:g.render_or_reuse(ticket(crf=30)),Corrupt))
        ck('invalid cache key denied',deny(lambda:g.approved_bytes('../escape'),ValueError))
    with Gateway(root,renderer_class=NextTestVersion) as g:
        nextv=g.render_or_reuse(t)
        ck('version tag change invalidates old key',nextv['key']!=key and nextv['state']=='candidate_created' and g.renderer.invocations['encode']==1)
        metrics['simulated_version_change']={'key':nextv['key'],'version_tag_only_test':True,'render_invocations':dict(g.renderer.invocations)}
    report={'checks':checks,'passed':len(checks),'metrics':metrics,'wall_seconds':round(time.monotonic()-start,6),'cpu_affinity':len(os.sched_getaffinity(0)),'scope':'Fresh authored silent visual synthetic fixtures only, R3 native worker/process, no external calls or media; not CSS, Origami/CIS production nor GUI.'}
    print(json.dumps(report,indent=2))
