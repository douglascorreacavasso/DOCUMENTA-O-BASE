"""Pinned Q3 adapter, local explicit upload, quarantined metadata; no source pixel retention."""
import base64,hashlib,json,os,re,subprocess,sys,tempfile,time,uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def canonical(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode('utf-8')
def get_records(data):
 p=data/'q3-refs.json';return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []
def save(data,rows):
 p=data/'q3-refs.json';q=data/'q3-refs.tmp';q.write_text(json.dumps(rows,ensure_ascii=False,allow_nan=False),encoding='utf-8');q.replace(p)
def handle(data,action,q):
 data.mkdir(parents=True,exist_ok=True);rows=get_records(data)
 if action=='list':return rows
 if action=='mine':
  if set(q)!={'authorized','sha256','base64','roi'} or q['authorized'] is not True or not re.fullmatch('[a-f0-9]{64}',q['sha256']) or len(q['base64'])>2800000:raise ValueError('scope')
  roi=q['roi']
  if roi is not None and (not isinstance(roi,list) or len(roi)!=4 or any(type(v) is not int for v in roi)):raise ValueError('roi')
  raw=base64.b64decode(q['base64'],validate=True)
  if len(raw)>2000000 or sha(raw)!=q['sha256'] or not raw.startswith(b'\x89PNG\r\n\x1a\n'):raise ValueError('source_pin')
  prior=next((r for r in rows if r['sourceSha256']==q['sha256'] and r.get('roi')==roi and r['state']!='rolled-back'),None)
  if prior:return prior
  if len(rows)>=30:raise ValueError('quota')
  with tempfile.TemporaryDirectory(prefix='cromaveu-q3-',dir=data) as td:
   src=Path(td)/'source.png';out=Path(td)/'receipt.json';src.write_bytes(raw)
   proc=subprocess.run([sys.executable,'-B',str(ROOT/'native'/'native_pipeline.py'),str(src),'--authorized','--sha256',q['sha256'],'--out',str(out)]+(['--roi',*map(str,roi)] if roi is not None else []),cwd=ROOT/'native',capture_output=True,timeout=30,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0),env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','MKL_NUM_THREADS':'1'})
   if proc.returncode or not out.exists() or out.stat().st_size>1000000:raise ValueError('native_pipeline_refused')
   r=json.loads(out.read_bytes());receipt=r['receiptSha256'];base={k:v for k,v in r.items() if k!='receiptSha256'};runner=json.loads(proc.stdout)
   if sha(canonical(base))!=receipt or runner['receiptSha256']!=receipt or r['sourceSha256']!=q['sha256'] or not r['reviewRequired'] or not r['source_unchanged'] or sha(src.read_bytes())!=q['sha256'] or r['q2_candidate']['automatic_training'] is not False or len(r['q2_candidate']['vector'])!=124:raise ValueError('receipt_guard')
  mapped=[]
  for engine in ('IRIS','OTA','VOTRA'):
   if not any(s['engine']==engine and s['state']=='native_executed' for s in r['engines']):continue
   regions=[{k:x[k] for k in ('x','y','w','h','color')} for x in r['regions'] if x['source']==engine]
   if not regions:continue
   pin=next(x for x in r['source_pins'] if ('/iris/core.py' in x['path'] if engine=='IRIS' else x['path'].endswith('material_appearance.py') if engine=='OTA' else x['path'].endswith('seg_cpu.py')))
   mapped.append({'schema':'cromaveu.perception/v1','engine':engine,'version':pin['commit']+':'+pin['git_blob_sha'],'sourceSha256':q['sha256'],'width':r['dimensions'][0],'height':r['dimensions'][1],'palette':[{'color':x['color'],'weight':x['fraction']} for x in r['palette']],'regions':regions})
  item={'id':str(uuid.uuid4()),'sourceSha256':q['sha256'],'roi':roi,'receiptSha256':receipt,'state':'quarantine','engines':[{'engine':s['engine'],'state':s['state']} for s in r['engines']],'reports':mapped,'q2VectorLength':124,'reviewRequired':True,'automaticTraining':False,'events':[{'state':'quarantine','time':time.time()}]};rows.append(item);save(data,rows);return item
 if set(q)!={'id'}:raise ValueError('scope')
 item=next((r for r in rows if r['id']==q['id']),None)
 if not item:raise ValueError('receipt_scope')
 nxt={'accept':'accepted','reject':'rejected','rollback':'rolled-back'}.get(action)
 if not nxt or not (item['state']=='quarantine' and nxt in ('accepted','rejected') or nxt=='rolled-back' and item['state']!='rolled-back' or item['state']==nxt):raise ValueError('invalid_transition')
 if item['state']!=nxt:item['state']=nxt;item['events'].append({'state':nxt,'time':time.time()});save(data,rows)
 return item
