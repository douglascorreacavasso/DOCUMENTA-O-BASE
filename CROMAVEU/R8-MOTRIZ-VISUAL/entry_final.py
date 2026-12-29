from pathlib import Path
import sys,threading,json,re,urllib.parse,os
BASE=Path(__file__).resolve().parent
SOURCE=BASE/'candidate'
sys.path.insert(0,str(SOURCE))
from server_quality import Handler,ThreadingHTTPServer
from miner import Miner
from evidence_api import summary as evidence_summary, evidence_plan
from ux_guard import gate, seed, POLICY, POLICY_SHA
class MiningHandler(Handler):
 def do_GET(self):
  if not self.local():return self.j(403,{'error':'local_only'})
  path=self.path.split('?',1)[0]
  m=re.fullmatch(r'/api/miner/(thumb|preview)/([0-9a-f]{64})',path)
  if m:
   try:return self.send(200,self.server.miner.preview(m[2],180 if m[1]=='thumb' else 1280),'image/png')
   except Exception:return self.j(404,{'error':'preview refused'})
  if path=='/api/pulses/evidence-summary':
   try:return self.j(200,evidence_summary(self.server.data/'visual-design-pulses.sqlite'))
   except (ValueError,TypeError,KeyError):return self.j(422,{'error':'evidence_memory_invalid'})
  if path=='/api/miner/source-boards':return self.j(200,self.server.miner.source_boards_summary())
  if path=='/api/miner/policy':return self.j(200,{'policy':POLICY,'sha':POLICY_SHA})
  if path=='/api/miner/status':return self.j(200,self.server.miner.status())
  if path=='/app.mjs':return self.send(200,(BASE/'app-miner.mjs').read_bytes(),'text/javascript; charset=utf-8')
  if path=='/miner-desk.mjs':return self.send(200,(BASE/'miner-desk.mjs').read_bytes(),'text/javascript; charset=utf-8')
  if path=='/miner-desk.css':return self.send(200,(BASE/'miner-desk.css').read_bytes(),'text/css; charset=utf-8')
  if path in ('/miner.html','/miner.js','/miner.css'):
   p=BASE/path[1:];return self.send(200,p.read_bytes(),{'html':'text/html; charset=utf-8','js':'text/javascript; charset=utf-8','css':'text/css; charset=utf-8'}[p.suffix[1:]])
  if path=='/':
   data=(SOURCE/'index.html').read_text(encoding='utf8').replace('</head>','<link rel="stylesheet" href="/miner-desk.css"></head>',1)
   return self.send(200,data.encode(),'text/html; charset=utf-8')
  return super().do_GET()
 def do_POST(self):
  if self.path=='/api/motriz/direcao-visual':
   from motriz_visual_api import handle as motriz_visual_handle
   return motriz_visual_handle(self)
  if self.path=='/api/layout-r24/proposals':
   from layout_r24_api import handle as layout_r24_handle
   return layout_r24_handle(self)
  if self.path=='/api/pulses/plan-with-evidence':return evidence_plan(self,SOURCE)
  if not self.path.startswith('/api/miner/'):return super().do_POST()
  if not self.local() or self.headers.get('Origin')!=f'http://127.0.0.1:{self.server.server_port}':return self.j(403,{'error':'local_origin'})
  try:
   n=int(self.headers.get('Content-Length',0))
   if self.path=='/api/miner/source-board':
    if not 1<=n<=20000000 or self.headers.get('Content-Type')!='application/octet-stream':raise ValueError('board scope')
    return self.j(200,self.server.miner.register_source_board(self.rfile.read(n),self.headers.get('X-Board-Sha',''),self.headers.get('X-Board-Domain',''),urllib.parse.unquote(self.headers.get('X-Board-Name',''))))
   if self.path=='/api/miner/import':
    if not 1<=n<=20000000 or self.headers.get('Content-Type')!='application/octet-stream':raise ValueError('image scope')
    name=urllib.parse.unquote(self.headers.get('X-Image-Name',''))
    if not name or len(name)>1024:raise ValueError('filename')
    return self.j(200,self.server.miner.import_image(name,self.rfile.read(n)))
   if not 2<=n<=512 or self.headers.get('Content-Type')!='application/json':raise ValueError('scope')
   obj=json.loads(self.rfile.read(n));m=self.server.miner;act=self.path.rsplit('/',1)[1]
   if act=='guard':return self.j(200,gate(obj))
   elif act=='refresh' and obj=={}:m.refresh()
   elif act=='play' and obj=={}:m.start()
   elif act=='pause' and obj=={}:m.pause()
   elif act=='watch' and set(obj)=={'enabled'}:m.set_watch(obj['enabled'])
   elif act=='ocr-representation' and set(obj)=={'sha','target','basis_sha'}:return self.j(200,m.register_ocr_representation(obj['sha'],obj['target'],obj['basis_sha']))
   elif act=='retry-foreground-error' and set(obj)=={'sha','expected_error','checkpoint_sha'}:return self.j(200,m.retry_foreground_error(obj['sha'],obj['expected_error'],obj['checkpoint_sha']))
   elif act=='review' and set(obj)=={'sha','state'}:m.review(obj['sha'],obj['state'])
   elif act=='quarantine' and set(obj)=={'sha','remove','reason'} and type(obj['remove']) is bool:m.quarantine(obj['sha'],obj['remove'],obj['reason'])
   elif act=='region-feedback' and set(obj)=={'sha','kind','idx','state'}:m.mark_region(obj['sha'],obj['kind'],obj['idx'],obj['state'])
   else:raise ValueError('action')
   return self.j(200,m.status())
  except Exception as e:return self.j(422,{'error':str(e)[:100]})
health='--health' in sys.argv
data=BASE/'health-data' if health else Path(os.environ['CV_WORKSPACE_ROOT']).resolve(strict=True)/'workspace-data';data.mkdir(exist_ok=True)
class LocalMiningServer(ThreadingHTTPServer):
 request_queue_size=64
s=LocalMiningServer(('127.0.0.1',0 if health else 52997),MiningHandler)
s.data=data;s.lock=threading.Lock();s.benches={};s.miner=Miner(data);seed(data/"visual-design-pulses.sqlite")
t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
try:
 print(f'http://127.0.0.1:{s.server_port}',flush=True);sys.stdin.readline()
finally:
 s.miner.pause()
 if s.miner.t:s.miner.t.join(125)
 s.shutdown();s.server_close();t.join(5)


