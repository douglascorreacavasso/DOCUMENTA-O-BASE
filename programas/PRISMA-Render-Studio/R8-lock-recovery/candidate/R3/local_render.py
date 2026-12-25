#!/usr/bin/env python3
"""PRISMA R3: strictly local, synthetic CPU render queue. No arbitrary media, path or command."""
import argparse, hashlib, json, math, os, queue, re, secrets, shutil, struct, subprocess, threading, time, wave
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parent
R1=ROOT.parent/'R1'
MAX_JOBS=8
MAX_ATTEMPTS=3
MAX_BODY=16384
MAX_OUTPUT=12_000_000
DRAFT_FIELDS={'format','resolution','fps','quality','engine','cache','preset','split','color','exposure','roughness','metallic','audio','channel'}
KEY=re.compile(r'[a-z0-9-]{16,80}\Z')
JOB=re.compile(r'[0-9a-f]{24}\Z')
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
def digest(obj):return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def validate(plan):
    if type(plan) is not dict or set(plan)!={'schema','plan','fixture','duration'} or plan['schema']!='prisma.local-render/1':raise ValueError('Invalid R3 envelope')
    if type(plan['duration']) is not int or plan['duration'] not in (1,2,3) or plan['fixture'] not in ('prism','orbit'):raise ValueError('Synthetic fixture/duration restricted')
    p=plan['plan']
    if type(p) is not dict or set(p)!={'fase','draft','queue'} or p['fase']!='R1-UI':raise ValueError('Expected R1 plan')
    d=p['draft']
    if type(d) is not dict or set(d)-DRAFT_FIELDS or any(type(v) is not str or len(v)>120 for v in d.values()):raise ValueError('Invalid draft')
    if d.get('format')!='MP4 (H.264)' or d.get('resolution')!='1280 × 720' or d.get('fps') not in ('24','30') or d.get('engine')!='CPU' or d.get('cache')!='E:/PRISMA/Cache':raise ValueError('Only MP4 H.264 720p 24/30 CPU synthetic; cache path inert')
    quality=d.get('quality','')
    if not re.fullmatch(r'\d{1,3}',quality) or not 0<=int(quality)<=100:raise ValueError('Invalid quality')
    q=p['queue']
    if type(q) is not list or len(q)>20 or any(type(x) is not dict or set(x)!={'name','format','preset'} or any(type(v) is not str or len(v)>120 for v in x.values()) for x in q):raise ValueError('Invalid inert R1 queue')
    return {'width':1280,'height':720,'fps':int(d['fps']),'seconds':plan['duration'],'fixture':plan['fixture'],'crf':round(32-14*int(quality)/100)}
class Cancelled(Exception):pass
def run_capture(args,timeout=20):
    r=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=timeout,check=False)
    if r.returncode:raise RuntimeError('FFmpeg/ffprobe failed: '+r.stderr.decode('utf8','replace')[-600:])
    return r.stdout
def fixture(folder,cfg,check,progress):
    w,h=160,90;n=cfg['fps']*cfg['seconds']
    for i in range(n):
        check()
        theta=2*math.pi*i/n;cx=80+round(24*math.sin(theta));cy=45+round(10*math.cos(theta))
        buf=bytearray()
        for y in range(h):
            for x in range(w):
                r,g,b=19+x//9,25+y//6,42+x//7
                if (x+y)%23<1 and y>62:r,g,b=42,60,78
                if cfg['fixture']=='prism' and 15<=y<=68 and abs(x-cx)<(y-15)*.67:
                    r,g,b=(90,232,215) if abs(abs(x-cx)-(y-15)*.67)<1.4 or y>65 else (124+(x%31),77+y,165)
                if cfg['fixture']=='orbit':
                    d=math.hypot(x-cx,y-cy)
                    if 17<d<21:r,g,b=240,170,96
                    elif d<=17:r,g,b=55+x%28,120+y,182
                    if abs(x-80)<1 and 9<y<82:r,g,b=80,200,210
                buf.extend((r,g,b))
        (folder/f'frame{i:03d}.ppm').write_bytes(f'P6\n{w} {h}\n255\n'.encode()+buf)
        progress(int((i+1)*25/n))
    samples=48000*cfg['seconds']
    with wave.open(str(folder/'tone.wav'),'wb') as f:
        f.setnchannels(1);f.setsampwidth(2);f.setframerate(48000)
        f.writeframes(b''.join(struct.pack('<h',int(3000*math.sin(2*math.pi*(330 if cfg['fixture']=='prism' else 440)*i/48000)*max(0,min(i/800,(samples-i-1)/800,1)))) for i in range(samples)))
    check()
class RenderQueue:
    def __init__(self,workspace,fixture_fn=fixture):
        self.root=Path(workspace);self.root.mkdir(mode=0o700,parents=False,exist_ok=False)
        self.ff=shutil.which('ffmpeg');self.fp=shutil.which('ffprobe')
        if not self.ff or not self.fp:raise RuntimeError('FFmpeg/ffprobe absent; no download')
        self.fixture_fn=fixture_fn
        self.jobs={};self.keys={};self.lock=threading.RLock();self.work=queue.Queue();self.closed=False
        self.worker=threading.Thread(target=self._worker,daemon=True);self.worker.start()
    def public(self,j):
        return {k:j[k] for k in ('id','state','progress','attempt','config','plan_sha256','receipt','error','history')}
    def snapshot(self):
        with self.lock:return [self.public(j) for j in self.jobs.values()]
    def get(self,jid):
        with self.lock:
            if not JOB.fullmatch(jid) or jid not in self.jobs:raise KeyError('Unknown job')
            return self.jobs[jid]
    def submit(self,key,plan):
        if type(key) is not str or not KEY.fullmatch(key):raise ValueError('Invalid idempotency key')
        cfg=validate(plan);d=digest(plan)
        with self.lock:
            if self.closed:raise RuntimeError('Queue closed')
            if key in self.keys:
                j=self.jobs[self.keys[key]]
                if j['plan_sha256']!=d:raise ValueError('Idempotency key conflict')
                return self.public(j),False
            if len(self.jobs)>=MAX_JOBS:raise ValueError('Queue logical job limit')
            jid=secrets.token_hex(12);j={'id':jid,'state':'queued','progress':0,'attempt':1,'config':cfg,'plan_sha256':d,'receipt':None,'error':None,'history':[],'cancel':threading.Event()}
            self.jobs[jid]=j;self.keys[key]=jid;self.work.put((jid,1));return self.public(j),True
    def cancel(self,jid):
        with self.lock:
            j=self.get(jid)
            if j['state'] in ('done','error','cancelled'):return self.public(j)
            j['cancel'].set()
            if j['state']=='queued':self._terminal(j,'cancelled')
            else:j['state']='cancelling'
            return self.public(j)
    def retry(self,jid,attempt):
        with self.lock:
            j=self.get(jid)
            if type(attempt) is not int or attempt!=j['attempt']:raise ValueError('Stale retry attempt')
            if j['state'] not in ('error','cancelled') or j['attempt']>=MAX_ATTEMPTS:raise ValueError('Not retryable')
            j.update(state='queued',progress=0,attempt=attempt+1,error=None,receipt=None,cancel=threading.Event())
            self.work.put((jid,j['attempt']));return self.public(j)
    def _terminal(self,j,state,error=None):
        j['state']=state;j['error']=error
        if state=='done':j['progress']=100
        j['history'].append({'attempt':j['attempt'],'state':state,'progress':j['progress'],'error':error})
    def _progress(self,j,v):
        with self.lock:
            if j['state']=='running':j['progress']=max(j['progress'],min(99,int(v)))
    def _check(self,j):
        if j['cancel'].is_set():raise Cancelled()
    def _process(self,j,args,timeout=30):
        # Fixed, locally constructed arguments; no shell, user media or network.
        with subprocess.Popen(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,encoding='utf8',errors='replace') as p:
            lines=queue.Queue(maxsize=512)
            def reader():
                for line in p.stdout:
                    try:lines.put(line,timeout=.1)
                    except queue.Full:pass
            t=threading.Thread(target=reader,daemon=True);t.start()
            deadline=time.monotonic()+timeout;tail=[]
            try:
                while p.poll() is None or t.is_alive() or not lines.empty():
                    self._check(j)
                    if time.monotonic()>deadline:raise RuntimeError('FFmpeg timeout')
                    try:line=lines.get(timeout=.05).strip()
                    except queue.Empty:continue
                    tail=(tail+[line])[-20:]
                    if line.startswith('out_time_us='):
                        try:self._progress(j,25+65*float(line.split('=',1)[1])/(1e6*j['config']['seconds']))
                        except ValueError:pass
                if p.wait()!=0:raise RuntimeError('FFmpeg failed: '+' | '.join(tail)[-600:])
            finally:
                if p.poll() is None:
                    p.terminate()
                    try:p.wait(timeout=2)
                    except subprocess.TimeoutExpired:p.kill();p.wait(timeout=2)
                t.join(timeout=1)
    def _encode(self,j):
        c=j['config'];folder=self.root/j['id']/('attempt-%d'%j['attempt']);folder.mkdir(parents=True,exist_ok=False)
        src=folder/'fixture';src.mkdir()
        t=time.monotonic()
        self.fixture_fn(src,c,lambda:self._check(j),lambda v:self._progress(j,v))
        out=folder/'output.partial.mp4'
        self._process(j,[self.ff,'-hide_banner','-loglevel','error','-nostdin','-n','-progress','pipe:1','-filter_threads','1','-framerate',str(c['fps']),'-i',str(src/'frame%03d.ppm'),'-i',str(src/'tone.wav'),'-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-threads','2','-c:a','aac','-b:a','96k','-pix_fmt','yuv420p','-crf',str(c['crf']),'-map_metadata','-1','-movflags','+faststart','-shortest','-t',str(c['seconds']),str(out)])
        self._check(j);self._progress(j,91)
        m=json.loads(run_capture([self.fp,'-v','error','-count_frames','-show_streams','-show_format','-of','json',str(out)]))
        v=[s for s in m['streams'] if s['codec_type']=='video'];a=[s for s in m['streams'] if s['codec_type']=='audio']
        if len(v)!=1 or len(a)!=1:raise RuntimeError('Stream count mismatch')
        v,a=v[0],a[0];duration=float(m['format']['duration']);size=out.stat().st_size
        if not (v['codec_name']=='h264' and v['width']==1280 and v['height']==720 and v['r_frame_rate']==str(c['fps'])+'/1' and int(v.get('nb_read_frames','0'))==c['fps']*c['seconds'] and v['pix_fmt']=='yuv420p' and a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==1 and abs(duration-c['seconds'])<.06 and 0<size<=MAX_OUTPUT):raise RuntimeError('Output contract mismatch')
        self._process(j,[self.ff,'-v','error','-nostdin','-threads','2','-i',str(out),'-f','null','-'])
        self._check(j)
        receipt={'schema':'prisma.render-receipt/1','id':j['id'],'attempt':j['attempt'],'plan_sha256':j['plan_sha256'],'config':c,'size_bytes':size,'sha256':sha(out),'duration_seconds':duration,'video_codec':'h264','audio_codec':'aac','width':1280,'height':720,'fps':v['r_frame_rate'],'frames':int(v['nb_read_frames']),'sample_rate':int(a['sample_rate']),'channels':1,'pixel_format':'yuv420p','decode_verified':True,'elapsed_seconds':round(time.monotonic()-t,6),'ffmpeg':run_capture([self.ff,'-version']).decode().splitlines()[0],'scope':'synthetic CPU only'}
        with self.lock:
            self._check(j);out.rename(folder/'output.mp4')
            (folder/'receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf8')
            j['receipt']=receipt;self._terminal(j,'done')
    def _worker(self):
        while True:
            item=self.work.get()
            if item is None:return
            jid,attempt=item
            with self.lock:
                j=self.jobs[jid]
                if j['attempt']!=attempt or j['state']!='queued':continue
                j['state']='running'
            try:self._encode(j)
            except Cancelled:
                with self.lock:self._terminal(j,'cancelled')
            except Exception as e:
                with self.lock:self._terminal(j,'cancelled' if j['cancel'].is_set() else 'error',None if j['cancel'].is_set() else str(e).replace(str(self.root),'<workspace>')[-700:])
    def download(self,jid):
        with self.lock:
            j=self.get(jid)
            if j['state']!='done':raise ValueError('Output not verified')
            p=self.root/jid/('attempt-%d'%j['attempt'])/'output.mp4'
            if not p.is_file() or p.stat().st_size!=j['receipt']['size_bytes'] or sha(p)!=j['receipt']['sha256']:raise ValueError('Receipt mismatch')
            return p.read_bytes()
    def close(self):
        with self.lock:
            self.closed=True
            for j in self.jobs.values():self.cancel(j['id'])
            self.work.put(None)
        self.worker.join(timeout=45)
        if self.worker.is_alive():raise RuntimeError('Worker shutdown timeout')
 
def create_server(renders,port=0):
    token=secrets.token_urlsafe(32)
    class Handler(BaseHTTPRequestHandler):
        def setup(self):super().setup();self.connection.settimeout(10)
        def log_message(self,*args):pass
        def reply(self,status,data,ctype='application/json'):
            if isinstance(data,dict) or isinstance(data,list):data=json.dumps(data).encode()
            self.send_response(status);self.send_header('Content-Type',ctype);self.send_header('Content-Length',str(len(data)))
            self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self' blob:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers();self.wfile.write(data)
        def fail(self,status,e):self.reply(status,{'error':str(e)})
        def preflight(self,api=False):
            origin='http://127.0.0.1:'+str(self.server.server_port)
            if self.headers.get('Host')!=origin[len('http://'):] or self.headers.get('Origin') not in (None,origin):
                self.fail(403,'Loopback only');return False
            if api and not secrets.compare_digest(self.headers.get('X-Prisma-Token',''),token):self.fail(403,'Token required');return False
            return True
        def do_GET(self):
            path=urlsplit(self.path).path
            if not self.preflight(path.startswith('/api/')):return
            try:
                if path=='/':
                    page=(R1/'index.html').read_text(encoding='utf8')
                    page=page.replace('</head>','<meta name="prisma-token" content="'+token+'"></head>').replace('</main>','<section id="r3-panel" class="card" style="margin:15px;padding:18px"></section></main>').replace('</body>','<script src="/bridge.js"></script></body>')
                    self.reply(200,page.encode(),'text/html; charset=utf-8')
                elif path in ('/app.js','/style.css','/prisma.svg','/bridge.js'):
                    file=(ROOT if path=='/bridge.js' else R1)/path[1:]
                    self.reply(200,file.read_bytes(),{'js':'text/javascript','css':'text/css','svg':'image/svg+xml'}[path.rsplit('.',1)[1]])
                elif path=='/api/jobs':self.reply(200,{'jobs':renders.snapshot()})
                elif re.fullmatch(r'/api/jobs/[0-9a-f]{24}/output',path):self.reply(200,renders.download(path.split('/')[3]),'video/mp4')
                elif re.fullmatch(r'/api/jobs/[0-9a-f]{24}',path):
                    with renders.lock:self.reply(200,renders.public(renders.get(path.split('/')[3])))
                else:self.fail(404,'Unknown route')
            except KeyError as e:self.fail(404,e)
            except (ValueError,OSError) as e:self.fail(409,e)
        def do_POST(self):
            path=urlsplit(self.path).path
            if not self.preflight(True):return
            try:
                if self.headers.get('Transfer-Encoding') or self.headers.get('Content-Type','').split(';')[0]!='application/json':raise ValueError('JSON only')
                n=int(self.headers.get('Content-Length','0'))
                if not 0<n<=MAX_BODY:raise ValueError('Body size bound')
                d=json.loads(self.rfile.read(n))
                if type(d) is not dict:raise ValueError('JSON object required')
                if path=='/api/jobs' and set(d)=={'idempotency_key','request'}:
                    j,created=renders.submit(d['idempotency_key'],d['request']);self.reply(201 if created else 200,j)
                elif re.fullmatch(r'/api/jobs/[0-9a-f]{24}/cancel',path) and not d:self.reply(200,renders.cancel(path.split('/')[3]))
                elif re.fullmatch(r'/api/jobs/[0-9a-f]{24}/retry',path) and set(d)=={'attempt'}:self.reply(200,renders.retry(path.split('/')[3],d['attempt']))
                else:self.fail(404,'Unknown route or fields')
            except KeyError as e:self.fail(404,e)
            except (ValueError,TypeError,RuntimeError) as e:self.fail(409,e)
    s=ThreadingHTTPServer(('127.0.0.1',port),Handler);s.daemon_threads=True
    return s,token
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--port',type=int,default=0);a=p.parse_args()
    if not re.fullmatch(r'run-[a-z0-9-]{1,40}',a.run):raise SystemExit('run name invalid')
    r=RenderQueue(ROOT/a.run);s,_=create_server(r,a.port)
    print('PRISMA R3 http://127.0.0.1:%d (private loopback)'%s.server_port,flush=True)
    try:s.serve_forever()
    except KeyboardInterrupt:pass
    finally:s.server_close();r.close()

