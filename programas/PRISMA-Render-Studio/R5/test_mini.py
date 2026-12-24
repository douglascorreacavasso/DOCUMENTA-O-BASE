"""New single synthetic fixture, real new process per operation; no browser/remote/media input."""
import base64, hashlib, importlib.util, json, os, subprocess, sys, time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CACHE=ROOT/'qa-cache-new'
CIS=ROOT.parent/'cis_medidor_pin.py'
assert not CACHE.exists(),'Fresh fixture only; do not repeat or overwrite.'
cb=CIS.read_bytes();assert hashlib.sha1(f'blob {len(cb)}\0'.encode()+cb).hexdigest()=='80572be7405e96f16db47cfe67ff0a1fbfe4366b'
spec=importlib.util.spec_from_file_location('cis_pin',CIS);cis=importlib.util.module_from_spec(spec);spec.loader.exec_module(cis)
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()
def sh(x):return hashlib.sha256(x).hexdigest()
checks={};ops=[];t0=time.monotonic()
def check(k,v):checks[k]=bool(v);assert v,k
def call(op=None,raw=None,**kw):
    msg=raw if raw is not None else canonical({'schema':'prisma.mini.request/1','op':op,**kw})
    start=time.monotonic();p=subprocess.run([sys.executable,'-B',str(ROOT/'mini_render.py'),'--cache-root',str(CACHE)],input=msg,capture_output=True,timeout=60)
    assert not p.stderr,p.stderr.decode()[-300:]
    r=json.loads(p.stdout);assert r['schema']=='prisma.mini.response/1';assert p.returncode==(0 if r['ok'] else 2)
    ops.append({'op':op or 'malformed','state':r.get('state'),'error':r.get('error'),'seconds':round(time.monotonic()-start,6),'native_setup':r.get('native_setup'),'invocations':r.get('invocations')})
    return r
def zero(r):return r['invocations']=={'encode':0,'probe':0,'decode':0}
source={'shape':'ribbon','seed':203,'palette':'amber'}
ticket={'schema':'prisma.silent-render-ticket/1','program':'prisma-demo','source':source,'source_sha256':sh(canonical(source)),'params':{'width':320,'height':180,'fps':12,'seconds':1,'crf':23}}
source_html='<html><body><div data-cis-decorative="true" aria-hidden="true" style="width:120px;height:70px;pointer-events:none;background:linear-gradient(#162639,#34978f);box-shadow:2px 3px 4px #122030"></div></body></html>'
review=cis.analyze(source_html,[480,320],threshold=1)['proposal'];assert review
hold=call('review-cis',review=review);check('actual_native_cis_review_abstained',hold['state']=='blocked_browser_validation' and hold['source_sha256']==review['source_sha256'] and hold['target_count']==1 and not hold['native_setup'] and zero(hold) and not CACHE.exists())
bad=dict(review,execute=True);q=call('review-cis',review=bad);check('cis_override_refused',q['error']=='INVALID' and not q['native_setup'] and zero(q))
q=call('render',ticket=review);check('cis_never_render_ticket',q['error']=='INVALID' and not q['native_setup'] and zero(q))
q=call('render',ticket=dict(ticket,source_sha256='0'*64));check('wrong_source_digest_refused_preprocess',q['error']=='INVALID' and not q['native_setup'] and zero(q))
q=call('render',ticket=dict(ticket,path='/tmp/no'));check('external_path_refused',q['error']=='INVALID' and not q['native_setup'] and zero(q))
q=call(raw=b'{"schema":"prisma.mini.request/1","op":"status","op":"render"}');check('duplicate_json_key_refused',q['error']=='INVALID' and not q['native_setup'])
q=call(raw=b' '*32769);check('oversize_refused',q['error']=='INVALID' and not q['native_setup'])
q=call('status',key='../outside');check('traversal_refused',q['error']=='INVALID' and not q['native_setup'])
new=call('render',ticket=ticket);k=new['key'];receipt=new['receipt'];digest=receipt['sha256'];check('native_first_render_once',new['state']=='candidate_created' and new['invocations']=={'encode':1,'probe':1,'decode':1} and receipt['audio_streams']==0 and receipt['decode_verified'] is True and receipt['frames']==12)
state=call('status',key=k);check('candidate_status_zero_reencode',state['state']=='candidate' and zero(state))
q=call('read-approved',key=k);check('unapproved_asset_withheld',q['error']=='PENDING' and 'content_base64' not in q and zero(q))
q=call('read-candidate',key=k);b=base64.b64decode(q['content_base64'],validate=True);check('candidate_preview_only',q['state']=='review_only' and sh(b)==digest and zero(q))
q=call('approve',key=k,output_sha256=digest,confirmed=False);check('approval_explicit_required',q['error']=='INVALID' and not q['native_setup'])
q=call('approve',key=k,output_sha256='0'*64,confirmed=True);check('approval_hash_required',q['error']=='INVALID' and zero(q))
ok=call('approve',key=k,output_sha256=digest,confirmed=True);check('explicit_approval',ok['state']=='approved' and zero(ok))
same=call('render',ticket=ticket);check('fresh_process_reuse_zero_reencode',same['state']=='approved_hit' and same['receipt']==receipt and zero(same))
q=call('read-approved',key=k);check('approved_bytes_verified',q['state']=='approved_asset' and base64.b64decode(q['content_base64'],validate=True)==b and q['sha256']==digest and zero(q))
q=call('approve',key=k,output_sha256=digest,confirmed=True);check('approval_idempotent',q['state']=='already_approved' and zero(q))
q=call('status',key='f'*64);check('unknown_key_not_found',q['state']=='not_found' and zero(q))
# Deliberate corruption of own fresh test fixture; never touch a real cache.
p=CACHE/k/'output.mp4';damaged=b[:-1]+bytes([b[-1]^1]);p.write_bytes(damaged)
q=call('read-approved',key=k);check('corrupt_read_refused',q['error']=='CORRUPT' and 'content_base64' not in q and zero(q))
q=call('render',ticket=ticket);check('corrupt_not_rerendered',q['error']=='CORRUPT' and p.read_bytes()==damaged and zero(q))
check('all_processes_total_one_encode_probe_decode',all(sum(o['invocations'][x] for o in ops)==1 for x in ('encode','probe','decode')))
check('one_entry_no_eviction',len([d for d in CACHE.iterdir() if d.is_dir()])==1)
# Export only the original known test bytes to separate, never repairing cache.
(ROOT/'qa-silent-preview.mp4').write_bytes(b)
proof={'schema':'prisma.mini.qa/1','checks':checks,'operations':ops,'elapsed_seconds':round(time.monotonic()-t0,6),'fixture':'new author-owned synthetic silent R4 fixture seed203; not CSS','receipt':{k:receipt[k] for k in ('sha256','size_bytes','duration_seconds','frames','width','height','audio_streams','decode_verified')},'cis':{'source_sha256':review['source_sha256'],'css_sha256':review['css_sha256'],'viewport':review['viewport'],'target_count':len(review['targets']),'browser_validation_required':True,'rendered':False},'notes':'Each native_setup=true includes R4 executable version/config setup; reported invocations are encode/probe/decode of media only. One process per operation.'}
(ROOT/'proof-mini.json').write_text(json.dumps(proof,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
print(json.dumps({'checks':len(checks),'passed':sum(checks.values()),'processes':len(ops),'elapsed_seconds':proof['elapsed_seconds'],'receipt':proof['receipt'],'reuse':next(o for o in ops if o['state']=='approved_hit'),'first':next(o for o in ops if o['state']=='candidate_created')}))
