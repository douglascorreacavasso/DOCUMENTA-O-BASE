#!/usr/bin/env python3
"""Separate process concurrency proof, distinct silent synthetic fixture."""
import os
os.sched_setaffinity(0,{min(os.sched_getaffinity(0))})
import multiprocessing as mp,tempfile,json,time
from pathlib import Path
from render_cache import Gateway,digest,Pending
def make_ticket():
    src={'shape':'ribbon','seed':141,'palette':'amber'}
    return {'schema':'prisma.silent-render-ticket/1','program':'prisma-demo','source':src,'source_sha256':digest(src),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':21}}
def worker(root,barrier,out):
    with Gateway(root) as g:
        barrier.wait(timeout=10)
        r=g.render_or_reuse(make_ticket())
        out.put({'state':r['state'],'key':r['key'],'sha256':r['receipt']['sha256'],'calls':dict(g.renderer.invocations),'elapsed':r['elapsed_seconds']})
def main():
    checks=[];start=time.monotonic()
    ctx=mp.get_context('spawn')
    with tempfile.TemporaryDirectory(prefix='prisma-r4-process-proof-') as tmp:
        root=str(Path(tmp)/'cache');bar=ctx.Barrier(2);out=ctx.Queue();ps=[ctx.Process(target=worker,args=(root,bar,out)) for _ in range(2)]
        try:
            for p in ps:p.start()
            results=[out.get(timeout=30) for _ in ps]
            for p in ps:p.join(5)
            assert all(p.exitcode==0 for p in ps);checks.append('two isolated process workers finished')
            assert sorted(x['state'] for x in results)==['candidate_created','candidate_reused'];checks.append('atomic directory lock dedupes across processes')
            assert len({x['key'] for x in results})==1 and len({x['sha256'] for x in results})==1;checks.append('same key and output digest')
            assert {k:sum(x['calls'][k] for x in results) for k in ('encode','decode','probe')}=={'encode':1,'decode':1,'probe':1};checks.append('exactly one encode/probe/decode across processes')
            with Gateway(root) as g:
                key=results[0]['key'];lock=Path(root)/('.lock-'+key);lock.mkdir()
                try:
                    try:
                        with g.claim(key,limit=.1):raise AssertionError('Stale lock was bypassed')
                    except Pending:checks.append('stale lock refuses without overwrite')
                finally:lock.rmdir()
                g.approve(key,results[0]['sha256'],True)
                assert g.render_or_reuse(make_ticket())['state']=='approved_hit' and g.renderer.invocations['encode']==0;checks.append('approved hit after both processes exit')
        finally:
            for p in ps:
                if p.is_alive():p.terminate();p.join(5)
            out.close()
    print(json.dumps({'checks':checks,'passed':len(checks),'process_results':results,'cpu_affinity':len(os.sched_getaffinity(0)),'wall_seconds':round(time.monotonic()-start,6),'scope':'local Linux filesystem; fresh silent synthetic ribbon, no external media'},indent=2))
if __name__=='__main__':main()
