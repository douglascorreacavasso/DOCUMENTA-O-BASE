"""R0.40 local unified shell and per-project quality service; no external network."""
import argparse, json, re, sys, mimetypes, threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'quality'))
from server import Bench
from quality_lab import plan, Ledger
from native_adapter import handle as native_handle
from redesign import handle as redesign_handle,load as redesign_load,save as redesign_save,constraints as design_constraints
from visual_pulse import VisualPulse
import hashlib,uuid,subprocess,os
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def send(self,status,data,mime):
  self.send_response(status);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.send_header('Content-Security-Policy',"default-src 'self'; img-src 'self' blob: data:; media-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'");self.end_headers();self.wfile.write(data)
 def j(self,n,x):self.send(n,json.dumps(x,ensure_ascii=False,allow_nan=False).encode(),'application/json; charset=utf-8')
 def local(self):return self.headers.get('Host')==f'127.0.0.1:{self.server.server_port}'
 def project(self,project):
  with self.server.lock:
   if project not in self.server.benches:
    if len(self.server.benches)>=64:raise ValueError('project_limit')
    b=Bench(self.server.data/project);b.screen['project']=project;self.server.benches[project]=b
   return self.server.benches[project]
 def do_GET(self):
  if not self.local():return self.j(403,{'error':'local_only'})
  path=self.path.split('?',1)[0]
  if path.startswith('/api/pulses/') and path.rsplit('/',1)[-1] in ('summary','desks','graph'):
   try:return self.j(200,getattr(VisualPulse(self.server.data/'visual-design-pulses.sqlite'),path.rsplit('/',1)[-1])())
   except Exception:return self.j(422,{'error':'pulso_indisponivel'})
  if path=='/launch-projects.json':
   p=ROOT/'launch-projects.json'
   if p.is_file():return self.send(200,p.read_bytes(),'application/json')
   return self.j(404,{'error':'no_launch_projects'})
  if path=='/design-learning-status.json':
   p=ROOT/'design-learning-status.json'
   if p.is_file():return self.send(200,p.read_bytes(),'application/json')
   return self.j(404,{'error':'no_learning_status'})
  if path=='/launch-project.json':
   p=ROOT/'launch-project.json'
   if p.is_file():return self.send(200,p.read_bytes(),'application/json')
   return self.j(404,{'error':'no_launch_project'})
  if path=='/ux-rules.json':return self.send(200,(ROOT/'ux-rules.json').read_bytes(),'application/json')
  original=re.fullmatch(r'/redesign/([a-f0-9-]{36})/original/([0-5])',path)
  if original:
   try:
    import base64,io,hashlib
    from PIL import Image
    root=self.server.data/original[1]/'redesign';s=json.loads((root/'session.json').read_text(encoding='utf8'));x=s['pages'][int(original[2])]
    if x['kind']=='snapshot' and x.get('originalPreview'):
     m=x['originalPreview'];f=root/m['name'];raw=f.read_bytes()
     if hashlib.sha256(raw).hexdigest()!=m['sha']:return self.j(422,{'error':'snapshot_integridade'})
     return self.send(200,raw,'image/png')
    if x['kind']!='photo':return self.j(404,{'error':'html_original_nao_rasterizado'})
    raw=base64.b64decode(x['original'],validate=True)
    if len(raw)>1300000 or hashlib.sha256(raw).hexdigest()!=x['sha']:return self.j(422,{'error':'original_integridade'})
    with Image.open(io.BytesIO(raw)) as im:mime={'PNG':'image/png','JPEG':'image/jpeg','WEBP':'image/webp'}.get(im.format);im.verify()
    if not mime:return self.j(422,{'error':'tipo_original'})
    return self.send(200,raw,mime)
   except Exception:return self.j(404,{'error':'original_indisponivel'})
  pg=re.fullmatch(r'/redesign/([a-f0-9-]{36})/progress',path)
  if pg:
   p=self.server.data/pg[1]/'redesign'/'progress.json'
   try:return self.j(200,json.loads(p.read_text(encoding='utf8')) if p.exists() else {'state':'idle','done':0,'total':0})
   except (OSError,ValueError):return self.j(200,{'state':'idle','done':0,'total':0})
  rd=re.fullmatch(r'/redesign/([a-f0-9-]{36})/(session|image/([a-f0-9]{32}-[0-5]\.png))',path)
  if rd:
   root=self.server.data/rd[1]/'redesign'
   try:
    if rd[2]=='session':
     with self.server.lock:return self.j(200,redesign_handle(root,'session',{}))
    p=root/rd[3]
    if p.is_file():return self.send(200,p.read_bytes(),'image/png')
   except Exception:return self.j(422,{'error':'redesign_read_refused'})
   return self.j(404,{'error':'not_found'})
  q3=re.fullmatch(r'/perception/([a-f0-9-]{36})/list',path)
  if q3:
   with self.server.lock:return self.j(200,native_handle(self.server.data/q3[1],'list',{}))
  m=re.fullmatch(r'/quality/([a-zA-Z0-9_-]{1,80})/(original\.png|patterns|preview/[a-f0-9]{64}\.png)',path)
  if m:
   try:
    b=self.project(m[1]);route=m[2]
    if route=='patterns':return self.j(200,b.patterns())
    p=b.source if route=='original.png' else b.work/route.split('/')[1]
    if p.exists() and (route=='original.png' or p.stem in b.plans):return self.send(200,p.read_bytes(),'image/png')
   except (ValueError,OSError):return self.j(422,{'error':'quality_unavailable'})
   return self.j(404,{'error':'not_found'})
  rel='index.html' if path=='/' else path[1:]
  if not (re.fullmatch(r'(?:[a-zA-Z0-9_-]+\.(?:html|mjs|css)|assets/[a-zA-Z0-9._-]+)',rel) or rel in {'cain-r19/R17/engine/goal.js','cain-r19/R17/engine/translate.js','cain-r19/R17/engine/contract.js','cain-r19/R18/engine/contract.js','cain-r19/R19/engine/contract.js'}):return self.j(404,{'error':'not_found'})
  try:
   p=ROOT/rel;mime={'.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.html':'text/html; charset=utf-8'}.get(p.suffix) or mimetypes.guess_type(p)[0] or 'application/octet-stream';return self.send(200,p.read_bytes(),mime)
  except OSError:return self.j(404,{'error':'not_found'})
 def do_POST(self):
  if not self.local() or self.headers.get('Origin')!=f'http://127.0.0.1:{self.server.server_port}':return self.j(403,{'error':'local_origin'})
  if self.path=='/api/pulses/neural':
   try:
    n=int(self.headers.get('Content-Length','0'))
    if not 0<n<=12000:raise ValueError('size')
    q=json.loads(self.rfile.read(n));text=q.get('prompt','')
    if not isinstance(text,str) or not 1<=len(text)<=2000:raise ValueError('prompt')
    e={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','MKL_NUM_THREADS':'1','PYTHONUTF8':'1'};script=ROOT/'neural_design/R2/infer.py';proc=subprocess.run([sys.executable,'-B',str(script)],input=text.encode('utf8'),capture_output=True,env=e,timeout=25,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0));
    if proc.returncode:raise ValueError('motor neural consultivo indisponível')
    result=json.loads(proc.stdout.decode('utf8'));result['promoted']=False;return self.j(200,result)
   except (ValueError,TypeError,KeyError,subprocess.TimeoutExpired):return self.j(422,{'error':'neural consultivo não respondeu; regras explícitas permanecem inalteradas'})
  if self.path=='/api/pulses/plan':
   try:
    n=int(self.headers.get('Content-Length','0'))
    if not 0<n<=30000:raise ValueError('size')
    q=json.loads(self.rfile.read(n));return self.j(200,VisualPulse(self.server.data/'visual-design-pulses.sqlite').plan(**q))
   except (ValueError,TypeError,KeyError) as e:return self.j(422,{'error':str(e)[:180]})
  rd=re.fullmatch(r'/redesign/([a-f0-9-]{36})/(source|generate|feedback|select|reopen|export|artboard)',self.path)
  if rd:
   try:
    if self.headers.get('Content-Type')!='application/json' or self.headers.get('Transfer-Encoding'):raise ValueError('scope')
    n=int(self.headers.get('Content-Length','0'))
    if not 0<n<=6000000:raise ValueError('size')
    q=json.loads(self.rfile.read(n))
    root=self.server.data/rd[1]/'redesign';motor=VisualPulse(self.server.data/'visual-design-pulses.sqlite');receipt=None
    with self.server.lock:
     if rd[2]=='generate':
      s=redesign_load(root);notes=[v.get('note','') for v in (s or {}).get('votes',{}).values()] if s else [];command=q.get('command','') or 'Gerar variações de design'
      flags=design_constraints(command,notes);labels=[{'preserveColors':'preserve_palette','preserveIdentity':'preserve_identity','requiresStructure':'preserve_layout'}[k] for k,v in flags.items() if v];receipt=motor.plan(uuid.uuid4().hex,(' '.join([command,*notes]))[:10000],'redesign',labels)
      if receipt['state']=='abstain_conflict':return self.j(422,{'error':'Pedido contraditório: confirme quais restrições devem prevalecer.'})
     r=redesign_handle(root,rd[2],q)
     if receipt:
      ss=redesign_load(root);ss['generations'][-1]['pulse']={'request_id':receipt['request_id'],'receipt_sha':receipt['receipt_sha'],'hard_constraints':receipt['hard_constraints'],'pulses':[x['id'] for x in receipt['pulses']]};redesign_save(root,ss);r['generations'][-1]['pulse']=ss['generations'][-1]['pulse']
     if rd[2]=='feedback' and q.get('vote') in ('like','dislike','keep'):
      ss=redesign_load(root);g=next((g for g in ss['generations'] if any(v['id']==q['id'] for v in g['variants'])),None);pr=g.get('pulse') if g else None
      if pr:
       # User vote is quarantined evidence, never neural training or automatic promotion.
       try:
        with motor.db() as db:job=db.execute('SELECT receipt FROM jobs WHERE id=?',(pr['request_id'],)).fetchone()
        rc=json.loads(job[0]) if job else None;t=next((t for t in (rc or {}).get('trace',[]) if t['type']=='roteia'),None)
        if t:
         sha=hashlib.sha256(json.dumps(q,sort_keys=True,ensure_ascii=False).encode()).hexdigest();motor.feedback(sha[:32],pr['request_id'],pr['receipt_sha'],[t['src'],t['dst'],t['type']],'fail' if q['vote']=='dislike' else 'pass',sha)
       except Exception:pass
    return self.j(200,r)
   except (ValueError,StopIteration,TypeError,KeyError) as e:return self.j(422,{'error':str(e)[:140]})
   except Exception as e:return self.j(422,{'error':'gallery_failed_'+type(e).__name__})
  m=re.fullmatch(r'/quality/([a-zA-Z0-9_-]{1,80})/(plan|feedback|project-plan)',self.path)
  q3=re.fullmatch(r'/perception/([a-f0-9-]{36})/(mine|accept|reject|rollback)',self.path)
  if q3:
   try:
    if self.headers.get('Content-Type')!='application/json' or self.headers.get('Transfer-Encoding'):raise ValueError('scope')
    n=int(self.headers.get('Content-Length','0'))
    if not 0<n<=2900000:raise ValueError('size')
    body=json.loads(self.rfile.read(n))
    with self.server.lock:r=native_handle(self.server.data/q3[1],q3[2],body)
    return self.j(200,r)
   except Exception:return self.j(422,{'error':'native_scope_or_validation_refused'})
  if not m or self.headers.get('Content-Type')!='application/json' or self.headers.get('Transfer-Encoding'):return self.j(400,{'error':'request_scope'})
  try:
   n=int(self.headers.get('Content-Length','0')); assert 0<n<=524288
   q=json.loads(self.rfile.read(n));b=self.project(m[1]);prefix='/quality/'+m[1]
   if m[2]=='plan':
    r=b.calculate(q)
    for k in ('before','after'):
     if r[k]:r[k]=prefix+r[k]
   elif m[2]=='feedback':r=b.feedback(q)
   else:
    if set(q)!={'screen','hardware','level'} or q['screen']['project']!=m[1]:raise ValueError('project_scope')
    if q['screen']['assets']:raise ValueError('project_asset_requires_explicit_review')
    with b.lock:
     ledger=Ledger(b.ledger_path)
     try:r=plan(q['screen'],q['hardware'],q['level'],ledger)
     finally:ledger.close()
     b.plans[r['receipt_sha256']]=r
   return self.j(200,r)
  except (ValueError,TypeError,KeyError,AssertionError,IndexError):return self.j(422,{'error':'invalid_request_or_guard'})
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=0);p.add_argument('--data-dir',type=Path,required=True);a=p.parse_args();a.data_dir.mkdir(parents=True,exist_ok=True);s=ThreadingHTTPServer(('127.0.0.1',a.port),Handler);s.data=a.data_dir;s.lock=threading.Lock();s.benches={};print(f'CROMAVÉU http://127.0.0.1:{s.server_port}',flush=True)
 try:s.serve_forever()
 finally:s.server_close()
