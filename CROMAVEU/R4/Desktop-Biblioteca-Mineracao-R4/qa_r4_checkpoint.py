from pathlib import Path
import json,sqlite3,time,hashlib,subprocess,sys,os
from miner import Miner,OWN
b=Path(__file__).resolve().parent
d=b/'qa-r4-breakpoint-data';d.mkdir(exist_ok=True)
assert not (d/'design-mining.sqlite').exists()
m=Miner(d);x=m.import_image('own-ccs.png',OWN.read_bytes());h=x['sha']
m.start();deadline=time.time()+30
while time.time()<deadline:
 cs=m.status()
 if cs['progress'].get('step',0)>=1:break
 time.sleep(.03)
assert cs['counts']['running']==1 and cs['progress']['step']>=1
m.pause();m.t.join(120)
s=m.status();assert s['paused'] and s['counts']['pending']==1 and s['items'][0]['checkpoint']
n=s['items'][0]['checkpoint']['step'];assert n>=1
paused_partial=s['items'][0]['checkpoint']['partial'];assert paused_partial['analysis_size']
# Restart a new Miner from the on-disk checkpoint, retaining previous scan ID.
import miner
m2=Miner(d);assert m2.status()['items'][0]['checkpoint']['step']==n
orig=miner.extract;seen=[]
def wrap(p,progress,resume):
 seen.append(resume['step'])
 return orig(p,progress,resume)
miner.extract=wrap
m2.start();m2.t.join(120);s2=m2.status();assert s2['counts']['done']==1 and not s2['counts']['error'] and seen==[n]
assert s2['items'][0]['checkpoint'] is None and len(s2['scans'])==1
r=s2['items'][0]['result'];assert all(k in r for k in ('factories','ocr','regions','palette','ota_status','ota_outline'))
m3=Miner(d);m3.start();m3.t.join(10);assert m3.status()['counts']['done']==1 and len(m3.status()['scans'])==1
proof={'sha':h,'paused_step':n,'checkpoint_persisted':True,'resume_step':seen[0],'finished':s2['counts'],'scans':s2['scans'],'no_completed_replay':True,'ocr':len(r['ocr']),'geometry':len(r['regions']),'ota_contours':len(r['ota_outline']),'scope':'isolated real motor QA; simulated process restart after graceful stage pause, not physical power cut'}
(b/'qa-r4-checkpoint-receipt.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2),encoding='utf8'); print(json.dumps(proof),flush=True)

