from pathlib import Path
import json,os
from origami_prisma_bridge import Bridge,Refusal,ROOT,sha
source=ROOT.parent/'prisma-origami-r5-adapter'
prior=json.loads((source/'BIM-PRISMA-ORIGAMI-R5-ADAPTER.json').read_text())
bridge=Bridge(source/'QA-session');first=prior['receipts']['first'];checks={}
def refused(fn):
 try:fn();return False
 except Refusal as e:return e.code=='OPERATION_NOT_ALLOWED'
checks['approval_op_refused_before_subprocess']=refused(lambda:bridge.cli('approve',key=first['key'],output_sha256=first['preview_sha256'],confirmed=True)) and not bridge.calls
checks['unexpected_op_refused_before_subprocess']=refused(lambda:bridge.cli('anything',key=first['key'])) and not bridge.calls
base={'schema':'origami.prisma.preview/1','mode':'illustrative-preview','widths':[.63,.45,.82,.39],'height':.57,'angles':[22,-31,17],'palette':'amber','crf':23}
r,b=bridge.render_preview(base)
checks['prior_candidate_byte_exact_reused_without_encode']=r['state']=='candidate_reused' and r['preview_sha256']==first['preview_sha256'] and b==(source/'ORIGAMI-ribbon-review-only.mp4').read_bytes() and all(c['invocations']=={'encode':0,'probe':0,'decode':0} for c in bridge.calls)
blocked=bridge.cli('read-approved',key=first['key'])
checks['candidate_still_not_approved']=not blocked['ok'] and blocked['error']=='PENDING' and not r['approved']
out={'schema':'prisma-r5-origami-adapter-approval-boundary/1','source_prisma_r5':prior['source_prisma_r5'],'source_prisma_r4':prior['source_prisma_r4'],'source_origami':prior['source_origami'],'prior_receipt_sha256':sha((source/'BIM-PRISMA-ORIGAMI-R5-ADAPTER.json').read_bytes()),'candidate_adapter_sha256':sha((ROOT/'origami_prisma_bridge.py').read_bytes()),'checks':checks,'passed':sum(checks.values()),'total':len(checks),'native_operations':bridge.calls,'scope':'Source-only allowlist hardening. Prior fixture cache read only, no new media encode/decode/probe, approve refused before subprocess, no promotion, n8n/CCS/CROMAVEU untouched. No faithful geometry render.'}
(ROOT/'BIM-PRISMA-ORIGAMI-R5-SCOPE-HARDENING.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2));assert out['passed']==out['total']

