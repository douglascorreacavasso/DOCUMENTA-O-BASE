import copy,json,os,sys,tempfile,time
from pathlib import Path
from origami_prisma_bridge import Bridge,prepare,Refusal,ROOT,PINS,sha
os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
checks={};t0=time.monotonic()
def check(name,ok):checks[name]=bool(ok)
def refused(fn,code):
 try:fn()
 except Refusal as e:return e.code==code
 return False
def make_root(name):
 p=ROOT/name;p.mkdir(mode=0o700);return p
base={'schema':'origami.prisma.preview/1','mode':'illustrative-preview','widths':[.63,.45,.82,.39],'height':.57,'angles':[22,-31,17],'palette':'amber','crf':23}
# Each legitimate request computed by ORIGAMI native model, no imported/source media.
p=prepare(base);check('native_fold_actual',p['native_panel_count']==4 and p['native_vertices']==10 and max(p['native_geometry_errors'].values())<1e-12)
bridge=Bridge(make_root('QA-session'))
faithful,none=bridge.render_preview({**base,'mode':'faithful-geometry'})
check('faithful_abstained_prior_to_cache',faithful['state']=='blocked_geometry_unsupported' and none is None and not bridge.calls and not bridge.cache.exists())
check('unknown_external_fields_refused',refused(lambda:bridge.render_preview({**base,'asset_path':'fixture.mp4'}),'INVALID_REQUEST') and not bridge.calls)
check('program_injection_refused',refused(lambda:bridge.render_preview({**base,'program':'player-demo'}),'INVALID_REQUEST') and not bridge.calls)
first,video=bridge.render_preview(base)
check('actual_r5_candidate_render',first['state']=='candidate_created' and first['rendered'] and first['review_only'] and not first['approved'] and bridge.calls[0]['invocations']=={'encode':1,'probe':1,'decode':1})
check('native_readback_sha',sha(video)==first['preview_sha256']==first['render_receipt']['sha256'] and len(video)==first['preview_size'] and bridge.calls[-1]['state']=='review_only')
check('video_silent_cpu_native',first['render_receipt']['audio_streams']==0 and first['render_receipt']['frames']==12 and first['render_receipt']['decode_verified'] and first['render_receipt']['duration_seconds']==1.0)
# restart the external app adapter; cached preview may be read again, never approved.
other=Bridge(bridge.root);same,again=other.render_preview(base)
check('fresh_process_reuse_identical_bytes',same['state']=='candidate_reused' and not same['rendered'] and same['key']==first['key'] and again==video and other.calls[0]['invocations']=={'encode':0,'probe':0,'decode':0})
blocked=other.cli('read-approved',key=first['key'])
check('approved_readback_withheld',not blocked['ok'] and blocked['error']=='PENDING' and blocked['invocations']=={'encode':0,'probe':0,'decode':0})
var={**base,'angles':[24,-31,17]};pp=prepare(var)
check('changed_native_digest_descriptor',pp['geometry_sha256']!=p['geometry_sha256'] and pp['descriptor_sha256']!=p['descriptor_sha256'])
second,video2=other.render_preview(var)
check('changed_geometry_new_candidate_key',second['state']=='candidate_created' and second['key']!=first['key'] and sha(video2)==second['preview_sha256'])
crf,video3=other.render_preview({**base,'crf':27})
check('changed_parameter_new_key_same_fold',crf['state']=='candidate_created' and crf['key'] not in (first['key'],second['key']) and crf['native_source']['geometry_sha256']==p['geometry_sha256'] and sha(video3)==crf['preview_sha256'])
# Separate trusted local root never reads from earlier caller cache.
separate=Bridge(make_root('QA-separate'));missing=separate.cli('status',key=first['key'])
check('separate_root_not_found',missing['ok'] and missing['state']=='not_found' and missing['invocations']=={'encode':0,'probe':0,'decode':0})
# R5 program labels are allowlisted, not authentication. No render on unlisted program.
ticket=copy.deepcopy(p['ticket']);ticket['program']='player-arbitrary';denied=separate.cli('render',ticket=ticket)
check('r5_unlisted_program_refused',not denied['ok'] and denied['error']=='INVALID' and not denied['native_setup'] and denied['invocations']=={'encode':0,'probe':0,'decode':0})
# Find actual descriptor collision among bounded native ORIGAMI folds; no renders for search.
seen={};pair=None
for i in range(257):
 req={**base,'angles':[-64+i*.5,-31,17]};pr=prepare(req);d=pr['descriptor_sha256']
 if d in seen and seen[d][1]['geometry_sha256']!=pr['geometry_sha256']:
  pair=(seen[d],(req,pr));break
 seen[d]=(req,pr)
check('native_seed_alias_found',pair is not None)
if pair:
 collision=Bridge(make_root('QA-collision'));collision.bind(pair[0][1]);check('truncated_digest_alias_blocked_before_render',refused(lambda:collision.render_preview(pair[1][0]),'DESCRIPTOR_COLLISION_OR_BINDING_MISMATCH') and not collision.calls and not collision.cache.exists())
else:check('truncated_digest_alias_blocked_before_render',False)
all_calls=bridge.calls+other.calls+separate.calls
totals={k:sum(x['invocations'][k] for x in all_calls) for k in ('encode','probe','decode')}
check('only_three_native_encodes',totals=={'encode':3,'probe':3,'decode':3})
check('no_approval_operation',all(x['op']!='approve' for x in all_calls))
# preserve candidate preview bytes separately, not approved for application.
(ROOT/'ORIGAMI-ribbon-review-only.mp4').write_bytes(video)
proof={'schema':'prisma-r5-origami-native-adapter/1','source_prisma_r5':'2c988bf66d51d4dede1fe0165d8bfdce9ea605fc','source_prisma_r4':'abd72018f2af46fcfb5aec3f242987b26129d410','source_origami':'bff9fc643ca1f2e431256c5c6ad92cbb440ea898','source_sha256':{**PINS,'origami_prisma_bridge.py':sha((ROOT/'origami_prisma_bridge.py').read_bytes()),'test_origami_bridge.py':sha((ROOT/'test_origami_bridge.py').read_bytes())},'checks':checks,'passed':sum(checks.values()),'total':len(checks),'receipts':{'first':first,'reused':same,'changed_fold':second,'changed_crf':crf},'native_operations':all_calls,'native_totals':totals,'collision':{'distinct_native_folds_examined':len(seen)+1,'equal_descriptor':pair[0][1]['descriptor_sha256'] if pair else None,'different_geometry_hashes':[pair[0][1]['geometry_sha256'],pair[1][1]['geometry_sha256']] if pair else []},'elapsed_seconds':round(time.monotonic()-t0,6),'scope':'Real ORIGAMI Faixa native geometry and R5 CLI/R4/R3 CPU silent synthetic ribbon cache; illustrative preview ONLY not mesh/crease renderer. Candidate reuse readback only, approved bytes withheld, no approval, no CROMAVEU, no music/audio/media external, no promotion. Local trusted-process label, not authentication.'}
(ROOT/'BIM-PRISMA-ORIGAMI-R5-ADAPTER.json').write_text(json.dumps(proof,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
print(json.dumps({'checks':checks,'passed':proof['passed'],'total':proof['total'],'native_totals':totals,'first':first['preview_sha256'],'size':len(video),'elapsed':proof['elapsed_seconds'],'collision':proof['collision']},indent=2))
if proof['passed']!=proof['total']:raise SystemExit(1)

