"""One-shot bounded local JSON bridge to the pinned native PRISMA R4 gateway."""
import argparse, base64, hashlib, importlib.util, json, re, sys
from pathlib import Path
R4_SHA='009f1dc9346315b38078e08fc62ebe5edf2ac95c661adcefbd94fa7cef8a0a22'
MAX_REQUEST=32768
KEY=re.compile(r'[a-f0-9]{64}\Z')
OPS={'render','status','read-candidate','approve','read-approved','review-cis'}
def exact(x,k):return type(x) is dict and set(x)==set(k.split())
def key(x):return type(x) is str and bool(KEY.fullmatch(x))
def fail():raise ValueError('invalid')
def strict_object(pairs):
    d={}
    for k,v in pairs:
        if k in d:fail()
        d[k]=v
    return d
def read_request(data):
    if len(data)>MAX_REQUEST:fail()
    try:r=json.loads(data.decode('utf-8'),object_pairs_hook=strict_object,parse_constant=lambda _:fail())
    except (UnicodeError,ValueError,RecursionError):fail()
    if type(r) is not dict or r.get('schema')!='prisma.mini.request/1' or type(r.get('op')) is not str or r['op'] not in OPS:fail()
    op=r['op'];fields={'render':'ticket','status':'key','read-candidate':'key','approve':'key output_sha256 confirmed','read-approved':'key','review-cis':'review'}[op]
    if not exact(r,'schema op '+fields):fail()
    if 'key' in r and not key(r['key']):fail()
    if op=='approve' and (r['confirmed'] is not True or not key(r['output_sha256'])):fail()
    return r

def review_cis(r):
    # A static potential review is intentionally not a render ticket.
    if not exact(r,'schema source_sha256 source_encoding css_sha256 viewport targets approval_required browser_validation_required execute'):fail()
    if r['schema']!='prisma.render.review.v1' or r['source_encoding']!='utf8-logical-text' or not key(r['source_sha256']) or not key(r['css_sha256']):fail()
    if r['approval_required'] is not True or r['browser_validation_required'] is not True or r['execute'] is not False:fail()
    v=r['viewport'];t=r['targets']
    if type(v) is not list or len(v)!=2 or any(type(n) is not int or not 1<=n<=16384 for n in v):fail()
    if type(t) is not list or not 1<=len(t)<=32:fail()
    seen=set()
    for m in t:
        if not exact(m,'inline_ordinal style_sha256 eligibility') or type(m['inline_ordinal']) is not int or m['inline_ordinal']<=0 or m['inline_ordinal'] in seen or not key(m['style_sha256']) or m['eligibility']!='potential_only':fail()
        seen.add(m['inline_ordinal'])
    return {'state':'blocked_browser_validation','source_sha256':r['source_sha256'],'css_sha256':r['css_sha256'],'viewport':v,'target_count':len(t),'rendered':False,'approved':False}
def native():
    p=Path(__file__).resolve().parents[1]/'R4'/'render_cache.py'
    if hashlib.sha256(p.read_bytes()).hexdigest()!=R4_SHA:raise RuntimeError('pinned source mismatch')
    spec=importlib.util.spec_from_file_location('prisma_native_r4',p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def base(op,ok=True,**kw):return {'schema':'prisma.mini.response/1','op':op,'ok':ok,**kw}
def run(data,root,quota):
    op=None;count={'encode':0,'probe':0,'decode':0};native_setup=False
    try:
        r=read_request(data);op=r['op']
        if op=='review-cis':return base(op,native_setup=False,invocations=count,**review_cis(r['review'])),0
        g=native()
        if op=='render':g.validated_ticket(r['ticket']) # refuse before any gateway/process
        try:
            with g.Gateway(root,max_cache_bytes=quota) as gw:
                native_setup=True
                try:
                    if op=='render':out=gw.render_or_reuse(r['ticket'])
                    elif op=='approve':
                        out=gw.approve(r['key'],r['output_sha256'],True)
                    elif op=='status':
                        if not gw.path(r['key']).exists():return base(op,native_setup=True,invocations=count,state='not_found'),0
                        with gw.claim(r['key']):
                            m,_,approved=gw.read(r['key'])
                        out={'key':r['key'],'state':'approved' if approved else 'candidate','receipt':m['receipt']}
                    else:
                        if not gw.path(r['key']).exists():return base(op,native_setup=True,invocations=count,state='not_found'),0
                        b=gw.approved_bytes(r['key']) if op=='read-approved' else gw.candidate_bytes(r['key'])
                        out={'state':'approved_asset' if op=='read-approved' else 'review_only','key':r['key'],'mime':'video/mp4','sha256':g.digest_bytes(b),'size_bytes':len(b),'content_base64':base64.b64encode(b).decode('ascii')}
                    return base(op,native_setup=True,invocations=dict(gw.renderer.invocations),**out),0
                finally:count=dict(gw.renderer.invocations)
        except g.Corrupt:return base(op,False,error='CORRUPT',native_setup=native_setup,invocations=count),2
        except g.Pending:return base(op,False,error='PENDING',native_setup=native_setup,invocations=count),2
        except g.Quota:return base(op,False,error='QUOTA',native_setup=native_setup,invocations=count),2
    except (ValueError,TypeError,KeyError,RecursionError):return base(op,False,error='INVALID',native_setup=native_setup,invocations=count),2
    except (OSError,RuntimeError):return base(op,False,error='NATIVE_FAILURE',native_setup=native_setup,invocations=count),2

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache-root',type=Path,required=True,help='Trusted local configuration, never from request JSON')
    p.add_argument('--quota',type=int,default=256*1024*1024)
    args=p.parse_args()
    if not args.cache_root.is_absolute() or not 1<=args.quota<=1024*1024*1024:
        print(json.dumps(base(None,False,error='INVALID_CONFIGURATION')));return 2
    data=sys.stdin.buffer.read(MAX_REQUEST+1);out,code=run(data,args.cache_root,args.quota)
    print(json.dumps(out,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False));return code
if __name__=='__main__':raise SystemExit(main())
