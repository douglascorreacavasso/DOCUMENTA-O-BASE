"""Standalone candidate bench 13, local synthetic design only."""
import argparse,hashlib,io,json,os,re,secrets,tempfile,threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from PIL import Image,ImageDraw
from quality_lab import plan,Ledger,convert_planned_asset,digest
from patterns import load_model,retrieve
from fixture import screen as pattern_screen
ROOT=Path(__file__).resolve().parent
MODEL="ef12e0d2b3f961ce06e2c264cc950386ec29a003aa11774c85cd33ced74f6706"
LEVELS=("economico","equilibrado","alto","cinematografico","auto")
def source_asset(path):
 im=Image.new("RGB",(2048,1024),"#100C22");d=ImageDraw.Draw(im)
 for x in range(0,2048,32):
  for y in range(0,1024,32):
   r=(x*17+y*7)%113;d.rectangle((x,y,x+31,y+31),fill=(30+r//2,24+r//4,60+r))
 for n in range(32):
  x=(n*177)%2048;y=(n*353)%1024;d.ellipse((x-70,y-70,x+70,y+70),outline=["#826BFF","#55E1CF","#F05EA8","#FFB18E"][n%4],width=5)
 buffer=io.BytesIO();im.save(buffer,format="PNG");raw=buffer.getvalue()
 if path.exists():
  if path.read_bytes()!=raw:raise ValueError("synthetic_source_pin")
 else:
  with path.open("xb") as f:f.write(raw)
 return hashlib.sha256(raw).hexdigest()
def sample(pin):
 return {"project":"cromaveu-demo","viewport":[800,600],"components":[{"id":"heading","role":"heading","box":[30,25,500,48],"fg":"#F7F4FF","bg":"#100C22","font_px":24,"bold":True,"solid_background":True,"text":"Laboratório visual","focus_visible":True},{"id":"button","role":"button","box":[30,92,160,44],"fg":"#F7F4FF","bg":"#322559","font_px":16,"bold":True,"solid_background":True,"text":"Abrir projeto","focus_visible":True}],"assets":[{"id":"backdrop","w":2048,"h":1024,"css_w":512,"css_h":256,"locked":False,"decorative":True,"sha256":pin}],"motion":[{"id":"ambient","kind":"filter","essential":False,"static_alternative":True,"duration_ms":600}],"brand":["#100C22","#826BFF","#F05EA8","#FFB18E","#55E1CF","#F7F4FF"]}
class Bench:
 def __init__(self,work):
  self.work=work;work.mkdir(parents=True,exist_ok=True)
  self.source=work/"synthetic-original.png";self.pin=source_asset(self.source);self.screen=sample(self.pin);self.ledger_path=work/"feedback-v1.sqlite";self.plans={};self.lock=threading.Lock()
  self.model=load_model(ROOT/("pattern-model-"+MODEL+".json"),MODEL)
 def calculate(self,p):
  if set(p)!={"level","max_asset_px","rgba_budget_mib","composite_budget_mpix","reduced_motion"} or p["level"] not in LEVELS:raise ValueError("input_scope")
  h={k:p[k] for k in ("max_asset_px","rgba_budget_mib","composite_budget_mpix","reduced_motion")};h["gpu_verified"]=False
  with self.lock:
   ledger=Ledger(self.ledger_path)
   try:r=plan(self.screen,h,p["level"],ledger)
   finally:ledger.close()
   rid=r["receipt_sha256"];variant=None
   if r["status"]=="candidate":
    a=r["chosen"]["assets"][0]
    if a["convert"]:
     target=self.work/(rid+".png")
     if not target.exists():convert_planned_asset(r,"backdrop",self.source,target)
     variant="/preview/"+rid+".png"
    else:variant="/original.png"
   self.plans[rid]=r
   if len(self.plans)>128:self.plans.pop(next(iter(self.plans)))
   return {"plan":r,"before":"/original.png","after":variant,"source_unchanged":hashlib.sha256(self.source.read_bytes()).hexdigest()==self.pin}
 def feedback(self,p):
  if set(p)!={"receipt","event","accepted"} or type(p["accepted"]) is not bool:raise ValueError("input_scope")
  with self.lock:
   if p["receipt"] not in self.plans:raise ValueError("unknown_plan")
   ledger=Ledger(self.ledger_path)
   try:return {"recorded":ledger.feedback(p["event"],self.plans[p["receipt"]],p["accepted"]),"receipt":p["receipt"],"accepted":p["accepted"]}
   finally:ledger.close()
 def patterns(self):
  return retrieve(self.model,pattern_screen(0,4,1),method="baseline")
def server(b,port=0):
 class Handler(BaseHTTPRequestHandler):
  def log_message(self,*a):pass
  def reply(self,status,data,mime="application/json; charset=utf-8"):
   self.send_response(status);self.send_header("Content-Type",mime);self.send_header("Content-Length",str(len(data)));self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff");self.send_header("Content-Security-Policy","default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' blob:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'");self.end_headers();self.wfile.write(data)
  def j(self,status,v):self.reply(status,json.dumps(v,ensure_ascii=False,allow_nan=False).encode())
  def local(self):return self.headers.get("Host")==f"127.0.0.1:{self.server.server_port}"
  def do_GET(self):
   if not self.local():return self.j(403,{"error":"local_only"})
   static={"/":("index.html","text/html; charset=utf-8"),"/style.css":("style.css","text/css; charset=utf-8"),"/app.js":("app.js","text/javascript; charset=utf-8")}
   if self.path in static:
    p,m=static[self.path];return self.reply(200,(ROOT/p).read_bytes(),m)
   if self.path=="/api/patterns":return self.j(200,b.patterns())
   if self.path=="/original.png":return self.reply(200,b.source.read_bytes(),"image/png")
   m=re.fullmatch(r"/preview/([a-f0-9]{64})\.png",self.path)
   if m and m.group(1) in b.plans:
    p=b.work/(m.group(1)+".png")
    if p.exists():return self.reply(200,p.read_bytes(),"image/png")
   return self.j(404,{"error":"route_not_found"})
  def do_POST(self):
   if not self.local() or self.headers.get("Origin")!=f"http://127.0.0.1:{self.server.server_port}":return self.j(403,{"error":"local_origin"})
   if self.path not in ("/api/plan","/api/feedback") or self.headers.get("Content-Type")!="application/json" or self.headers.get("Transfer-Encoding"):return self.j(400,{"error":"request_scope"})
   try:
    n=int(self.headers.get("Content-Length","0"))
    if not 0<n<=8192:raise ValueError()
    p=json.loads(self.rfile.read(n));r=b.calculate(p) if self.path=="/api/plan" else b.feedback(p);return self.j(200,r)
   except (ValueError,TypeError,KeyError):return self.j(422,{"error":"invalid_request_or_guard"})
 return ThreadingHTTPServer(("127.0.0.1",port),Handler)
def main():
 p=argparse.ArgumentParser();p.add_argument("--port",type=int,default=0);p.add_argument("--data-dir",type=Path);q=p.parse_args()
 if q.data_dir:
  q.data_dir.mkdir(parents=True,exist_ok=True);s=server(Bench(q.data_dir),q.port);print(f"Local QA http://127.0.0.1:{s.server_port}",flush=True)
  try:s.serve_forever()
  finally:s.server_close()
 else:
  with tempfile.TemporaryDirectory() as d:
   s=server(Bench(Path(d)),q.port);print(f"Local QA http://127.0.0.1:{s.server_port}",flush=True)
   try:s.serve_forever()
   finally:s.server_close()
if __name__=="__main__":main()

