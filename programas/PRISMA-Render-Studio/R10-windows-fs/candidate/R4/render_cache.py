#!/usr/bin/env python3
"""PRISMA R4 silent cache experiment. No arbitrary media, network, command or audio."""
import hashlib, importlib.util, json, math, os, re, secrets, shutil, stat, tempfile, threading, time
from contextlib import contextmanager
from pathlib import Path
ROOT=Path(__file__).resolve().parent
R3_PATH=ROOT.parent/'R3'/'local_render.py'
R3_SHA='18622067fc3b5f30c410c1854adad5ca2003485c1e320f4a4b7012d80f191a03'
MAX_OUTPUT=4_000_000
DEFAULT_CACHE_BYTES=256*1024*1024
MAX_CACHE_BYTES=1024*1024*1024
KEY=re.compile(r'[a-f0-9]{64}\Z')
JOB_ID=re.compile(r'[a-f0-9]{24}\Z')
LEGACY_GATEWAY_SHA='ebf5d4fcf653df5cf4aeef1c017a3a7f3502b8d0e95747995bf349cf25f70bad'
R10_PREVIOUS_GATEWAY_SHA='2edb7cd63745d40edb843c776fa43824f10550efb8172d8e10cd198fd61cd502'
R9_GATEWAY_SHA='626fa515df6de3a85f6ad792e1dd9554c52feaed971ebf46dd3035f9bb8c67de'
R8_GATEWAY_SHA='3977b69ce563fc398070552b606dfc7c1ce1cf7b5a03d9f68d145c61b33654fa'
R7_GATEWAY_SHA='009f1dc9346315b38078e08fc62ebe5edf2ac95c661adcefbd94fa7cef8a0a22'
R6_GATEWAY_SHA='a46eeaf9b8d4780362d0bf35b3267182f475106e5136839e16f1d1d1ab7ca59f'
STAGE=re.compile(r'\.stage-([a-f0-9]{64})-([a-f0-9]{16})\Z')
QUARANTINE=re.compile(r'\.quarantine-([a-f0-9]{64})-([a-f0-9]{16})\Z')
PROGRAMS={'origami-demo','cis-demo','prisma-demo'}
def digest_bytes(b):return hashlib.sha256(b).hexdigest()
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()
def digest(x):return digest_bytes(canonical(x))
if digest_bytes(R3_PATH.read_bytes())!=R3_SHA:raise RuntimeError('Pinned PRISMA R3 source mismatch')
spec=importlib.util.spec_from_file_location('prisma_r3_pin',R3_PATH)
r3=importlib.util.module_from_spec(spec);spec.loader.exec_module(r3)
class Corrupt(RuntimeError):pass
class Pending(RuntimeError):pass
class Quota(RuntimeError):pass
win=None
if os.name=='nt':
    p=ROOT/'windows_fs.py'
    if digest_bytes(p.read_bytes())!='19bd4356357bf432ad6466eb97e7953ceec266259ec1e149a6148f13d0005fbc':raise RuntimeError('Pinned Windows filesystem source mismatch')
    win_spec=importlib.util.spec_from_file_location('prisma_win_fs',p)
    win=importlib.util.module_from_spec(win_spec);win_spec.loader.exec_module(win)
def win_private(path):
    if win is not None:
        try:win.private(path)
        except (OSError,win.Unsafe) as exc:raise Corrupt('Unsafe Windows cache ACL or reparse point') from exc
def unsafe_link(st):
    return win is not None and not win.plain(st)
def regular(path,max_size):
    st=path.lstat()
    if not stat.S_ISREG(st.st_mode) or st.st_size<=0 or st.st_size>max_size:raise Corrupt('Cache file type or size invalid')
    if unsafe_link(st) or win is not None and st.st_nlink!=1:raise Corrupt('Unsafe Windows cache object')
    win_private(path)
    return st.st_size
def directory(path):
    if path.is_symlink() or not path.is_dir() or unsafe_link(path.lstat()):raise Corrupt('Cache directory invalid')
    win_private(path)
def load_json(path):
    try:
        regular(path,16384)
        def pairs(items):
            d={}
            for k,v in items:
                if k in d:raise ValueError('duplicate JSON key')
                d[k]=v
            return d
        def bad_constant(_):raise ValueError('nonfinite JSON constant')
        v=json.loads(path.read_bytes(),object_pairs_hook=pairs,parse_constant=bad_constant)
        if type(v) is not dict:raise ValueError()
        return v
    except (OSError,ValueError,TypeError,RecursionError) as e:raise Corrupt('Cache metadata unavailable or invalid') from e
def fsync_dir(path):
    if win is not None:
        try:win.checkpoint_directory(path)
        except (OSError,win.Unsafe) as exc:raise Corrupt('Unsafe Windows directory checkpoint') from exc
        return
    fd=os.open(path,os.O_RDONLY|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
def rename_no_replace(source,dest):
    if win is not None:
        win.rename_no_replace(source,dest);return
    # Linux-only atomic no-clobber rename; unsupported platforms fail closed.
    import ctypes
    libc=ctypes.CDLL(None,use_errno=True)
    try:rename=libc.renameat2
    except AttributeError as exc:raise RuntimeError('Atomic renameat2 required') from exc
    rename.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_char_p,ctypes.c_uint]
    rename.restype=ctypes.c_int
    if rename(-100,os.fsencode(source),-100,os.fsencode(dest),1)!=0:
        err=ctypes.get_errno();raise OSError(err,os.strerror(err),str(dest))
def write_new(path,data):
    with path.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
def fixture(folder,config,check,progress):
    """Author-owned silent raster animation; no music, audio, images or model input."""
    w,h=160,90;n=config['fps']*config['seconds'];src=config['source'];seed=src['seed']
    palettes={'ocean':(70,220,208),'amber':(235,170,80)}
    rgb=palettes[src['palette']]
    for i in range(n):
        check();buf=bytearray()
        for y in range(h):
            for x in range(w):
                bg=(19+x//12,26+y//9,45+y//8);phase=(i*3+seed)%64
                if src['shape']=='tile':
                    on=((x+phase)//12+(y//12))%2==0 and 24<x<136 and 12<y<78
                else:
                    band=25+((x*2+phase)%60)
                    on=abs(y-band)<6 and 12<x<148
                buf.extend(rgb if on else bg)
        (folder/f'frame{i:03d}.ppm').write_bytes(f'P6\n{w} {h}\n255\n'.encode()+buf)
        progress(int((i+1)*25/n))
    check()
def validated_ticket(t):
    if type(t) is not dict or set(t)!={'schema','program','source','source_sha256','params'} or t['schema']!='prisma.silent-render-ticket/1' or type(t['program']) is not str or t['program'] not in PROGRAMS:raise ValueError('Invalid ticket/program')
    s=t['source'];p=t['params']
    if type(s) is not dict or set(s)!={'shape','seed','palette'} or type(s['shape']) is not str or s['shape'] not in ('tile','ribbon') or type(s['palette']) is not str or s['palette'] not in ('ocean','amber') or type(s['seed']) is not int or not 0<=s['seed']<=255:raise ValueError('Only synthetic descriptor allowed')
    if t['source_sha256']!=digest(s):raise ValueError('Source digest mismatch')
    if type(p) is not dict or set(p)!={'width','height','fps','seconds','crf'} or (p['width'],p['height'])!=(320,180) or type(p['width']) is not int or type(p['height']) is not int or type(p['fps']) is not int or p['fps'] not in (12,24) or type(p['seconds']) is not int or p['seconds'] not in (1,2) or type(p['crf']) is not int or not 18<=p['crf']<=32:raise ValueError('Only bounded CPU silent output')
    return {'source':dict(s),**p}
def exact_fields(obj,fields):
    return type(obj) is dict and set(obj)==set(fields.split())
def hex64(x):
    return type(x) is str and KEY.fullmatch(x) is not None
def strict_int(x,expected):
    return type(x) is int and x==expected
def finite_number(x,minimum,maximum):
    return type(x) in (int,float) and minimum<=x<=maximum and math.isfinite(x)
def validate_cache_manifest(m,key,expected=None):
    # Validate the semantic relationship of the cached output receipt to its plan;
    # hashing the media bytes alone does not validate the width, codec or other receipt fields.
    if not exact_fields(m,'schema key identity receipt') or m['schema']!='prisma.cache-candidate/1' or m['key']!=key:
        raise Corrupt('Manifest key mismatch')
    ident=m['identity'];r=m['receipt']
    if not exact_fields(ident,'schema program source_sha256 params renderer') or ident['schema']!='prisma.cache-key/1' or type(ident['program']) is not str or ident['program'] not in PROGRAMS or not hex64(ident['source_sha256']):
        raise Corrupt('Invalid cache identity')
    p=ident['params']
    if not exact_fields(p,'width height fps seconds crf') or not strict_int(p['width'],320) or not strict_int(p['height'],180) or type(p['fps']) is not int or p['fps'] not in (12,24) or type(p['seconds']) is not int or p['seconds'] not in (1,2) or type(p['crf']) is not int or not 18<=p['crf']<=32:
        raise Corrupt('Invalid cache parameters')
    render=ident['renderer']
    hashes='r3_source_sha256 gateway_source_sha256 ffmpeg_version_sha256 ffprobe_version_sha256 ffmpeg_binary_sha256 ffprobe_binary_sha256'
    if not exact_fields(render,'version '+hashes) or render['version']!='r4-silent-cache/1' or any(not hex64(render[h]) for h in hashes.split()) or render['r3_source_sha256']!=R3_SHA or render['gateway_source_sha256'] not in (LEGACY_GATEWAY_SHA,R6_GATEWAY_SHA,R7_GATEWAY_SHA,R8_GATEWAY_SHA,R9_GATEWAY_SHA,R10_PREVIOUS_GATEWAY_SHA,digest_bytes(Path(__file__).read_bytes())):
        raise Corrupt('Invalid or unsupported renderer identity')
    if digest(ident)!=key or expected is not None and ident!=expected:
        raise Corrupt('Manifest identity digest mismatch')
    fields='schema id attempt plan_sha256 size_bytes sha256 duration_seconds video_codec audio_streams width height fps frames decode_verified elapsed_seconds'
    if not exact_fields(r,fields) or r['schema']!='prisma.render-receipt/1' or type(r['id']) is not str or not JOB_ID.fullmatch(r['id']) or not strict_int(r['attempt'],1) or r['plan_sha256']!=key or not hex64(r['sha256']):
        raise Corrupt('Receipt identity invalid')
    if type(r['size_bytes']) is not int or not 0<r['size_bytes']<=MAX_OUTPUT or r['decode_verified'] is not True or not strict_int(r['audio_streams'],0) or r['video_codec']!='h264' or not strict_int(r['width'],p['width']) or not strict_int(r['height'],p['height']) or not strict_int(r['fps'],p['fps']) or not strict_int(r['frames'],p['fps']*p['seconds']) or not finite_number(r['duration_seconds'],0,3) or abs(r['duration_seconds']-p['seconds'])>=.06 or not finite_number(r['elapsed_seconds'],0,1e9):
        raise Corrupt('Receipt contradicts cached plan')
    return r

class SilentRenderer(r3.RenderQueue):
    """Native R3 worker, progress/process/cancel/download reused; new silent encoder only."""
    VERSION='r4-silent-cache/1'
    def __init__(self,run):
        self.invocations={'encode':0,'decode':0,'probe':0};super().__init__(run,fixture_fn=fixture)
        ffv=r3.run_capture([self.ff,'-version']);fpv=r3.run_capture([self.fp,'-version'])
        self.identity={'version':self.VERSION,'r3_source_sha256':R3_SHA,'gateway_source_sha256':digest_bytes(Path(__file__).read_bytes()),'ffmpeg_version_sha256':digest_bytes(ffv),'ffprobe_version_sha256':digest_bytes(fpv),'ffmpeg_binary_sha256':r3.sha(Path(self.ff)),'ffprobe_binary_sha256':r3.sha(Path(self.fp))}
    def submit_silent(self,cfg,plan_sha):
        with self.lock:
            if self.closed or len(self.jobs)>=8:raise RuntimeError('Queue closed or full')
            jid=secrets.token_hex(12);j={'id':jid,'state':'queued','progress':0,'attempt':1,'config':cfg,'plan_sha256':plan_sha,'receipt':None,'error':None,'history':[],'cancel':threading.Event()}
            self.jobs[jid]=j;self.work.put((jid,1));return jid
    def _encode(self,j):
        c=j['config'];folder=self.root/j['id']/'attempt-1';folder.mkdir(parents=True,exist_ok=False);src=folder/'fixture';src.mkdir()
        t=time.monotonic();self.fixture_fn(src,c,lambda:self._check(j),lambda v:self._progress(j,v))
        out=folder/'output.partial.mp4';self.invocations['encode']+=1
        self._process(j,[self.ff,'-hide_banner','-loglevel','error','-nostdin','-n','-progress','pipe:1','-filter_threads','1','-framerate',str(c['fps']),'-i',str(src/'frame%03d.ppm'),'-vf','scale=320:180:flags=lanczos','-c:v','libx264','-threads','1','-an','-pix_fmt','yuv420p','-crf',str(c['crf']),'-map_metadata','-1','-movflags','+faststart','-t',str(c['seconds']),str(out)])
        self._check(j);self._progress(j,91);self.invocations['probe']+=1
        m=json.loads(r3.run_capture([self.fp,'-v','error','-count_frames','-show_streams','-show_format','-of','json',str(out)]));streams=m['streams']
        if len(streams)!=1 or streams[0]['codec_type']!='video':raise RuntimeError('Unexpected stream, audio forbidden')
        v=streams[0];duration=float(m['format']['duration']);size=out.stat().st_size
        if not(v['codec_name']=='h264' and v['width']==320 and v['height']==180 and v['r_frame_rate']==str(c['fps'])+'/1' and int(v.get('nb_read_frames','0'))==c['fps']*c['seconds'] and v['pix_fmt']=='yuv420p' and abs(duration-c['seconds'])<.06 and 0<size<=MAX_OUTPUT):raise RuntimeError('Output contract mismatch')
        self.invocations['decode']+=1;self._process(j,[self.ff,'-v','error','-nostdin','-threads','1','-i',str(out),'-an','-f','null','-']);self._check(j)
        receipt={'schema':'prisma.render-receipt/1','id':j['id'],'attempt':1,'plan_sha256':j['plan_sha256'],'size_bytes':size,'sha256':r3.sha(out),'duration_seconds':duration,'video_codec':'h264','audio_streams':0,'width':320,'height':180,'fps':c['fps'],'frames':int(v['nb_read_frames']),'decode_verified':True,'elapsed_seconds':round(time.monotonic()-t,6)}
        with self.lock:
            self._check(j);out.rename(folder/'output.mp4');j['receipt']=receipt;self._terminal(j,'done')
    def render(self,cfg,key):
        jid=self.submit_silent(cfg,key);deadline=time.monotonic()+45
        while time.monotonic()<deadline:
            with self.lock:
                j=self.get(jid);state=j['state'];receipt=j['receipt']
            if state=='done':return self.download(jid),receipt
            if state in ('error','cancelled'):raise RuntimeError('Silent render failed')
            time.sleep(.03)
        self.cancel(jid);raise RuntimeError('Silent render timeout')
class Gateway:
    def __init__(self,root,renderer_class=SilentRenderer,max_cache_bytes=DEFAULT_CACHE_BYTES):
        if type(max_cache_bytes) is not int or not 1<=max_cache_bytes<=MAX_CACHE_BYTES:raise ValueError('Cache quota invalid')
        self.max_cache_bytes=max_cache_bytes
        self.root=Path(root).absolute()
        if self.root.is_symlink():raise Corrupt('Cache root symlink')
        if win is not None:
            try:win.make_root(self.root)
            except (OSError,win.Unsafe) as exc:raise Corrupt('Windows cache root must be private local NTFS') from exc
        else:
            self.root.mkdir(mode=0o700,parents=False,exist_ok=True);directory(self.root)
            if self.root.stat().st_mode&0o077:raise ValueError('Cache directory must be private (0700)')
        self.work=tempfile.TemporaryDirectory(prefix='prisma-r4-run-')
        try:self.renderer=renderer_class(Path(self.work.name)/'native')
        except BaseException:self.work.cleanup();raise
    def close(self):self.renderer.close();self.work.cleanup()
    def __enter__(self):return self
    def __exit__(self,*_):self.close()
    def identity(self,ticket):
        cfg=validated_ticket(ticket)
        ident={'schema':'prisma.cache-key/1','program':ticket['program'],'source_sha256':ticket['source_sha256'],'params':dict(ticket['params']),'renderer':self.renderer.identity}
        return digest(ident),ident,cfg
    def path(self,key):
        if type(key) is not str or not KEY.fullmatch(key):raise ValueError('Invalid cache key')
        p=self.root/key
        if p.is_symlink() or p.exists() and unsafe_link(p.lstat()):raise Corrupt('Cache entry link or reparse')
        return p
    @staticmethod
    def _validate_lock(st):
        if not stat.S_ISREG(st.st_mode) or st.st_nlink!=1 or st.st_size!=0 or unsafe_link(st) or win is None and (st.st_uid!=os.getuid() or st.st_mode&0o077):
            raise Corrupt('Unsafe lock file or legacy lock directory; review manually')
    @contextmanager
    def _lock_directory(self,lock,limit=50):
        if win is not None:
            try:
                with win.lock(lock,limit):yield
            except win.Busy as exc:raise Pending('Cache lock busy') from exc
            except win.Unsafe as exc:raise Corrupt('Unsafe Windows lock; review manually') from exc
            return
        # Kernel releases the advisory lock on crash. Keep the inode: unlinking
        # after release can create two owners on two different inodes.
        try:import fcntl
        except ImportError as exc:raise RuntimeError('POSIX flock required; lock protocol unsupported') from exc
        try:fd=os.open(lock,os.O_RDWR|os.O_CREAT|os.O_NOFOLLOW|os.O_NONBLOCK,0o600)
        except OSError as exc:raise Corrupt('Lock path invalid; do not migrate implicitly') from exc
        try:
            st=os.fstat(fd);self._validate_lock(st);deadline=time.monotonic()+limit
            while True:
                try:fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB);break
                except BlockingIOError:
                    if time.monotonic()>deadline:raise Pending('Cache lock busy')
                    time.sleep(.05)
            live=lock.lstat();self._validate_lock(live)
            if (live.st_dev,live.st_ino)!=(st.st_dev,st.st_ino):raise Corrupt('Lock inode changed')
            yield
        finally:os.close(fd)
    def claim(self,key,limit=50):
        self.path(key);return self._lock_directory(self.root/('.lock-'+key),limit)
    def quota_lock(self):
        return self._lock_directory(self.root/'.quota-lock')
    def residue_size(self,entry):
        # Only bounded, private transaction artifacts are eligible; unknown
        # contents, links and legacy stages are never migrated automatically.
        st=entry.lstat()
        if not stat.S_ISDIR(st.st_mode) or unsafe_link(st) or win is None and (st.st_uid!=os.getuid() or st.st_mode&0o077):raise Corrupt('Unsafe transaction directory')
        win_private(entry)
        result=0
        for p in entry.iterdir():
            if p.name not in ('output.mp4','manifest.json'):raise Corrupt('Unknown transaction artifact')
            st=p.lstat();limit=MAX_OUTPUT if p.name=='output.mp4' else 16384
            if not stat.S_ISREG(st.st_mode) or st.st_nlink!=1 or unsafe_link(st) or win is None and st.st_uid!=os.getuid() or st.st_size>limit:raise Corrupt('Unsafe transaction artifact')
            win_private(p)
            result+=st.st_size
        return result
    def recover_stage(self,key,ident):
        # Caller holds exclusive key and quota locks. Existing key always wins.
        matches=[e for e in self.root.iterdir() if (m:=STAGE.fullmatch(e.name)) and m.group(1)==key]
        if not matches:return None
        if len(matches)!=1:raise Corrupt('Multiple transaction residues; review manually')
        e=matches[0];self.residue_size(e);self.require_space(0)
        try:
            if {p.name for p in e.iterdir()}!={'output.mp4','manifest.json'}:raise Corrupt('Incomplete transaction')
            m=load_json(e/'manifest.json');r=validate_cache_manifest(m,key,ident);data=(e/'output.mp4').read_bytes()
            if (e/'manifest.json').read_bytes()!=canonical(m) or len(data)!=r['size_bytes'] or digest_bytes(data)!=r['sha256']:raise Corrupt('Incomplete transaction receipt/output')
        except (Corrupt,OSError,ValueError):
            q=self.root/e.name.replace('.stage-','.quarantine-',1)
            rename_no_replace(e,q);fsync_dir(self.root)
            return None  # Retry native render; original residue remains counted.
        fsync_dir(e);p=self.path(key);rename_no_replace(e,p);fsync_dir(self.root)
        self.read(key,ident);return r
    def usage(self):
        """Logical artifact bytes, caller must hold quota lock for reserve/mutate."""
        used=0;entries=0
        for entry in self.root.iterdir():
            if entry.name=='.quota-lock' or re.fullmatch(r'\.lock-[a-f0-9]{64}',entry.name):
                self._validate_lock(entry.lstat());win_private(entry);continue  # Persistent metadata, zero artifact bytes.
            if STAGE.fullmatch(entry.name) or QUARANTINE.fullmatch(entry.name):
                used+=self.residue_size(entry);continue
            if not KEY.fullmatch(entry.name):raise Corrupt('Unknown or abandoned cache entry; review manually')
            directory(entry);entries+=1
            for p in entry.iterdir():
                if p.name not in ('output.mp4','manifest.json','approval.json'):raise Corrupt('Unknown cache artifact; review manually')
                used+=regular(p,MAX_OUTPUT if p.name=='output.mp4' else 16384)
            if not (entry/'output.mp4').is_file() or not (entry/'manifest.json').is_file():raise Corrupt('Incomplete cache entry')
        return {'logical_bytes':used,'entries':entries,'max_bytes':self.max_cache_bytes}
    def require_space(self,additional):
        info=self.usage()
        if info['logical_bytes']+additional>self.max_cache_bytes:raise Quota('Cache byte quota exceeded; nothing evicted')
        return info
    def read(self,key,expected=None):
        p=self.path(key);directory(p);m=load_json(p/'manifest.json')
        r=validate_cache_manifest(m,key,expected)
        try:
            n=regular(p/'output.mp4',MAX_OUTPUT);data=(p/'output.mp4').read_bytes()
        except OSError as e:raise Corrupt('Cache output unavailable') from e
        if n!=len(data) or n!=r.get('size_bytes') or digest_bytes(data)!=r.get('sha256'):raise Corrupt('Cache output hash/size mismatch')
        approved=False;a=p/'approval.json'
        if a.exists() or a.is_symlink():
            proof=load_json(a)
            if proof!={'schema':'prisma.cache-approval/1','key':key,'output_sha256':r['sha256'],'manifest_sha256':digest(m),'decision':'approved'}:raise Corrupt('Approval mismatch')
            approved=True
        return m,data,approved
    def render_or_reuse(self,ticket):
        key,ident,cfg=self.identity(ticket);start=time.monotonic()
        with self.claim(key):
            p=self.path(key)
            if p.exists():
                m,_,approved=self.read(key,ident)
                return {'key':key,'state':'approved_hit' if approved else 'candidate_reused','receipt':m['receipt'],'elapsed_seconds':round(time.monotonic()-start,6)}
            with self.quota_lock():
                # Only this owner renders, then atomically promotes an immutable candidate bundle.
                recovered=self.recover_stage(key,ident)
                if recovered is not None:return {'key':key,'state':'candidate_recovered','receipt':recovered,'elapsed_seconds':round(time.monotonic()-start,6)}
                self.require_space(1)
                data,receipt=self.renderer.render(cfg,key)
                m={'schema':'prisma.cache-candidate/1','key':key,'identity':ident,'receipt':receipt}
                # Validate worker contract BEFORE the stage is created; an invalid receipt
                # must not poison a cache key or prevent a later legitimate render.
                r=validate_cache_manifest(m,key,ident)
                if type(data) is not bytes or len(data)!=r['size_bytes'] or digest_bytes(data)!=r['sha256']:raise Corrupt('Render receipt mismatch')
                manifest_bytes=canonical(m);self.require_space(len(data)+len(manifest_bytes))
                stage=self.root/('.stage-'+key+'-'+secrets.token_hex(8))
                if win is not None:
                    try:win.create_private_directory(stage)
                    except (OSError,win.Unsafe) as exc:raise Corrupt('Unsafe Windows stage creation') from exc
                else:stage.mkdir(mode=0o700)
                fsync_dir(self.root)
                # Never delete evidence on an interrupted/failed transaction.
                write_new(stage/'output.mp4',data);write_new(stage/'manifest.json',manifest_bytes);fsync_dir(stage)
                rename_no_replace(stage,p);fsync_dir(self.root)
                self.read(key,ident)
                return {'key':key,'state':'candidate_created','receipt':receipt,'elapsed_seconds':round(time.monotonic()-start,6)}
    def approve(self,key,expected_output_sha,confirmed=False):
        if confirmed is not True or type(expected_output_sha) is not str or not KEY.fullmatch(expected_output_sha):raise ValueError('Explicit approval and expected output hash required')
        with self.claim(key):
            m,_,approved=self.read(key)
            if m['receipt']['sha256']!=expected_output_sha:raise ValueError('Approval output digest mismatch')
            if approved:return {'state':'already_approved','key':key}
            with self.quota_lock():
                p=self.path(key);tmp=p/('.approval-'+secrets.token_hex(8)+'.tmp')
                try:
                    a={'schema':'prisma.cache-approval/1','key':key,'output_sha256':expected_output_sha,'manifest_sha256':digest(m),'decision':'approved'}
                    approval_bytes=canonical(a);self.require_space(len(approval_bytes))
                    write_new(tmp,approval_bytes)
                    if win is not None:rename_no_replace(tmp,p/'approval.json')
                    else:tmp.rename(p/'approval.json')
                    fsync_dir(p)
                finally:
                    if tmp.exists():tmp.unlink()
                self.read(key)
                return {'state':'approved','key':key}
    def approved_bytes(self,key):
        with self.claim(key):
            _,data,approved=self.read(key)
            if not approved:raise Pending('Candidate not approved')
            return data
    def candidate_bytes(self,key):
        """Explicit review preview, not approved reuse."""
        with self.claim(key):
            _,data,_=self.read(key);return data
