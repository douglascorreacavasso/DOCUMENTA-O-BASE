from pathlib import Path
import subprocess,sys,time,sqlite3,json
from miner import Miner,OWN
b=Path(__file__).resolve().parent;d=b/'qa-r4-crash-data';d.mkdir(exist_ok=True)
assert not (d/'design-mining.sqlite').exists()
m=Miner(d);x=m.import_image('own-ccs.png',OWN.read_bytes());h=x['sha']
child=subprocess.Popen([sys.executable,'-B','-c',"from pathlib import Path;from miner import Miner;import time;m=Miner(Path(r'"+str(d)+"'));m.start();time.sleep(120)"],cwd=b,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW)
try:
 deadline=time.time()+30;ck=None
 while time.time()<deadline:
  with sqlite3.connect(d/'design-mining.sqlite',timeout=2) as c:
   row=c.execute("select state from items where sha=?",(h,)).fetchone()
   ck=c.execute("select step,partial from checkpoints where sha=?",(h,)).fetchone()
  if row[0]=='running' and ck and ck[0]>=1:break
  time.sleep(.015)
 assert row[0]=='running' and ck
 child.terminate();child.wait(timeout=10)
finally:
 if child.poll() is None:child.terminate();child.wait(timeout=10)
with sqlite3.connect(d/'design-mining.sqlite') as c:
 phase=c.execute("select step from checkpoints where sha=?",(h,)).fetchone()[0]
 assert c.execute("select state from items where sha=?",(h,)).fetchone()[0]=='running'
 assert c.execute('pragma quick_check').fetchone()[0]=='ok'
m2=Miner(d);s=m2.status();assert s['counts']['pending']==1 and s['items'][0]['checkpoint']['step']==phase
import miner
orig=miner.extract;seen=[]
def wrap(p,progress,resume):seen.append(resume['step']);return orig(p,progress,resume)
miner.extract=wrap
m2.start();m2.t.join(120);s2=m2.status();assert s2['counts']['done']==1 and s2['counts']['error']==0 and seen==[phase] and len(s2['scans'])==1
proof={'sha':h,'abrupt_termination_of_own_child':True,'phase_committed_before_termination':phase,'sqlite_integrity':'ok','running_recovered_as_pending':True,'resumed_from_phase':seen[0],'result':s2['counts'],'scan_count':len(s2['scans']),'scope':'isolated motor process abrupt termination, simulated outage; no physical power cut'}
(b/'qa-r4-crash-receipt.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2),encoding='utf8');print(json.dumps(proof),flush=True)

