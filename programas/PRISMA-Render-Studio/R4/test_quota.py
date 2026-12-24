#!/usr/bin/env python3
"""Targeted final quota gate; new silent fixtures, one CPU."""
import os
os.sched_setaffinity(0,{min(os.sched_getaffinity(0))})
import concurrent.futures, json, multiprocessing as mp, tempfile, time
from pathlib import Path
from render_cache import Gateway,Quota,Corrupt,Pending,digest,digest_bytes
def ticket(seed,shape='tile'):
    src={'shape':shape,'seed':seed,'palette':'amber'}
    return {'schema':'prisma.silent-render-ticket/1','program':'prisma-demo','source':src,'source_sha256':digest(src),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':23}}
def deny(fn,kind):
    try:fn()
    except kind:return True
    return False
def worker(root,seed,barrier,out):
    with Gateway(root,max_cache_bytes=12000) as g:
        barrier.wait(timeout=10)
        try:
            r=g.render_or_reuse(ticket(seed));state=r['state']
        except Quota:state='quota_refused'
        out.put({'state':state,'calls':dict(g.renderer.invocations)})
def main():
    checks=[];metrics={};start=time.monotonic()
    def ck(n,v):assert v,n;checks.append(n)
    with tempfile.TemporaryDirectory(prefix='prisma-r4-quota-proof-') as td:
        root=Path(td)/'cache';t=ticket(193,'ribbon')
        with Gateway(root) as g:
            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
                a,b=[f.result() for f in [pool.submit(g.render_or_reuse,t),pool.submit(g.render_or_reuse,t)]]
            ck('post-quota-patch same key, one actual encode',sorted([a['state'],b['state']])==['candidate_created','candidate_reused'] and g.renderer.invocations=={'encode':1,'decode':1,'probe':1})
            key=a['key'];h=a['receipt']['sha256'];used=g.usage()['logical_bytes'];ck('candidate bytes include manifest exactly',used==sum(p.stat().st_size for p in (root/key).iterdir()))
            metrics['candidate_bytes']=used
        with Gateway(root,max_cache_bytes=used) as g:
            ck('full quota denies new ticket before render',deny(lambda:g.render_or_reuse(ticket(194)),Quota) and all(v==0 for v in g.renderer.invocations.values()))
            ck('full quota denies approval bytes without mutation',deny(lambda:g.approve(key,h,True),Quota) and deny(lambda:g.approved_bytes(key),Pending) and g.usage()['logical_bytes']==used)
        with Gateway(root) as g:
            g.approve(key,h,True);approved_used=g.usage()['logical_bytes'];ck('approval metadata counted',approved_used>used and approved_used==sum(p.stat().st_size for p in (root/key).iterdir()));metrics['approved_bytes']=approved_used
        with Gateway(root,max_cache_bytes=approved_used) as g:
            ck('full approved cache remains reusable',g.render_or_reuse(t)['state']=='approved_hit' and digest_bytes(g.approved_bytes(key))==h and all(v==0 for v in g.renderer.invocations.values()))
            ck('full quota refuses new entry no eviction',deny(lambda:g.render_or_reuse(ticket(195)),Quota) and g.usage()['entries']==1)
        tiny=Path(td)/'tiny'
        with Gateway(tiny,max_cache_bytes=100) as g:
            ck('new artifact too large refused before cache commit',deny(lambda:g.render_or_reuse(ticket(201,'ribbon')),Quota) and g.usage()['logical_bytes']==0 and g.usage()['entries']==0)
            ck('oversized candidate leaves no partial entry',not list(tiny.iterdir()))
        with Gateway(root) as g:
            odd=root/'.stage-abandoned-test';odd.mkdir()
            try:ck('abandoned stage blocks mutation, never deleted',deny(lambda:g.render_or_reuse(ticket(203)),Corrupt) and odd.is_dir() and g.renderer.invocations['encode']==0)
            finally:odd.rmdir()
        shared=str(Path(td)/'shared');ctx=mp.get_context('spawn');bar=ctx.Barrier(2);out=ctx.Queue();ps=[ctx.Process(target=worker,args=(shared,v,bar,out)) for v in (91,93)]
        try:
            for p in ps:p.start()
            result=[out.get(timeout=45) for p in ps]
            for p in ps:p.join(5)
            ck('two separate process quota requests finished',all(p.exitcode==0 for p in ps))
            ck('cross-process quota serializes different keys',sorted(x['state'] for x in result)==['candidate_created','quota_refused'])
            with Gateway(shared,max_cache_bytes=12000) as g:
                info=g.usage();ck('exact quota total not exceeded and one candidate retained',info['logical_bytes']<=12000 and info['entries']==1)
            metrics['cross_process_quota']={'results':result,'usage':info}
        finally:
            for p in ps:
                if p.is_alive():p.terminate();p.join(5)
            out.close()
    print(json.dumps({'checks':checks,'passed':len(checks),'metrics':metrics,'wall_seconds':round(time.monotonic()-start,6),'cpu_affinity':len(os.sched_getaffinity(0)),'scope':'Final quota patch; distinct authored silent fixtures and separate processes, logical artifact bytes, no private media'},indent=2))
if __name__=='__main__':main()
