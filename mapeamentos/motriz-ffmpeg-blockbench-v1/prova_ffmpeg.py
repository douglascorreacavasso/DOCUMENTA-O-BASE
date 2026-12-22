import hashlib,json,os,pathlib,struct,subprocess,tempfile,sys,wave
P=pathlib.Path
parent=P(__file__).resolve().parent
bin=P(os.environ['LOCALAPPDATA'])/'Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin'
SHA={'ffmpeg':'09948d4cdd0650da6ff5a87577469f2a218dc2615ae379f8f734d24c49de0f73','ffprobe':'a6618e99bb58869ded3c6f37b53aa1a8d701c3591dbb7b5b317d47369c112be2'}
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
for k,v in SHA.items():
    if sha(bin/(k+'.exe')) != v: raise RuntimeError('Local executable differs from verified release: '+k)
cases={}
def check(op,expected,observed):
    cases.setdefault(op,[]).append({'expected':expected,'observed':observed,'pass':expected==observed})
def invoke(exe, args):
    p=subprocess.run([str(bin/(exe+'.exe')),*args],capture_output=True,timeout=18,creationflags=subprocess.CREATE_NO_WINDOW)
    if p.returncode: raise RuntimeError(f'{exe} {args}: {p.stderr.decode(errors="replace")}')
    return p.stdout
def ff(*a): return invoke('ffmpeg',['-hide_banner','-loglevel','error','-nostdin','-n','-filter_threads','1','-filter_complex_threads','1',*map(str,a)])
def probe(p,kind='streams',*a): return json.loads(invoke('ffprobe',['-v','error','-protocol_whitelist','file,pipe','-of','json','-show_'+kind,*a,str(p)]))[kind]
def video(path,*a): return ff('-f','lavfi','-i','testsrc=size=64x48:rate=10:duration=1',*a,'-threads','1','-c:v','ffv1',path)
def raw(path): return ff('-protocol_whitelist','file,pipe','-i',path,'-pix_fmt','gray','-threads','1','-f','rawvideo','pipe:1')
def fixture_wav(p,n,rate,amp):
    with wave.open(str(p),'wb') as w:
        w.setparams((1,2,rate,n,'NONE','not compressed'))
        w.writeframes(struct.pack('<'+'h'*n,*[amp if i%2==0 else -amp for i in range(n)]))
def stream(p,field,expect,op,extra=()): check(op,expect,probe(p,'streams',*extra)[0][field])
def orig(x,y): return 20+y*16+x*3
with tempfile.TemporaryDirectory(prefix='ffmpeg-fixture-',dir=parent) as td:
    os.chdir(td)
    try:
        video('a.mkv')
        stream('a.mkv','codec_name','ffv1','encode.ffv1')
        stream('a.mkv','r_frame_rate','10/1','inspect.stream_rate')
        check('inspect.duration',1.0,float(probe('a.mkv','format')['duration']))
        check('inspect.count_frames',10,int(probe('a.mkv','streams','-count_frames')[0]['nb_read_frames']))
        for idx,(tw,th) in enumerate([(40,30),(26,20),(16,12)]):
            p=f'scale{idx}.mkv'; video(p,'-vf',f'scale={tw}:{th}:flags=neighbor')
            check('video.scale',[tw,th],[probe(p)[0][k] for k in ('width','height')])
        src=bytes(orig(x,y) for y in range(8) for x in range(8))
        P('gray.raw').write_bytes(src)
        def pix(f): return ff('-f','rawvideo','-pixel_format','gray','-video_size','8x8','-framerate','1','-i','gray.raw','-vf',f,'-pix_fmt','gray','-c:v','rawvideo','-threads','1','-f','rawvideo','pipe:1')
        for x,y,w,h in [(2,1,4,3),(0,4,8,4),(3,0,2,8)]:
            expected=[orig(i,j) for j in range(y,y+h) for i in range(x,x+w)]
            check('video.crop',[x,y,w,h,expected],[x,y,w,h,list(pix(f'crop={w}:{h}:{x}:{y}:exact=1'))])
        check('video.hflip',[orig(7-x,y) for y in range(8) for x in range(8)],list(pix('hflip')))
        check('video.vflip',[orig(x,7-y) for y in range(8) for x in range(8)],list(pix('vflip')))
        check('video.transpose',[orig(y,7-x) for y in range(8) for x in range(8)],list(pix('transpose=clock')))
        check('video.negate',[255-b for b in src],list(pix('negate')))
        check('video.pad',list(src[:8]),list(pix('pad=12:10:2:1:color=black')[14:22]))
        stream('a.mkv','width',64,'inspect.dimensions')
        for a,count in [(5,5),(20,20),(25,25)]:
            p=f'fps{a}.mkv'; video(p,'-vf',f'fps={a}')
            check('video.fps',[a,count],[int(probe(p)[0]['r_frame_rate'].split('/')[0]),int(probe(p,'streams','-count_frames')[0]['nb_read_frames'])])
        for idx,(a,b) in enumerate([(0.2,0.6),(0.1,0.3),(0.0,0.7)]):
            p=f'trim{idx}.mkv'; video(p,'-vf',f'trim=start={a}:end={b},setpts=PTS-STARTPTS')
            frames=probe(p,'frames','-select_streams','v:0')
            check('video.trim',round((b-a)*10),len(frames))
            check('time.reset_pts',0.0,float(frames[0]['pts_time']))
        for idx,(k,d) in enumerate([(2,0.2),(3,0.3),(4,0.4)]):
            p=f'pts{idx}.mkv'; video(p,'-vf',f'setpts={k}*PTS','-fps_mode','passthrough')
            frames=probe(p,'frames','-select_streams','v:0')
            check('time.setpts',[k,d],[k,round(float(frames[1]['pts_time'])-float(frames[0]['pts_time']),6)])
        ff('-protocol_whitelist','file,pipe','-i','a.mkv','-i','a.mkv','-filter_complex','[0:v][1:v]concat=n=2:v=1:a=0[v]','-map','[v]','-threads','1','-c:v','ffv1','concat.mkv')
        frames=probe('concat.mkv','frames')
        check('video.concat_filter',[20,1.0],[len(frames),float(frames[10]['pts_time'])])
        P('concat.txt').write_text("ffconcat version 1.0\nfile a.mkv\nfile a.mkv\n",encoding='ascii')
        ff('-protocol_whitelist','file,pipe','-f','concat','-safe','1','-i','concat.txt','-map','0:v:0','-c','copy','joined.mkv')
        check('container.concat_copy',20,len(probe('joined.mkv','packets')))
        ff('-protocol_whitelist','file,pipe','-i','a.mkv','-c','copy','copied.mkv')
        check('container.remux_copy',hashlib.sha256(raw('a.mkv')).hexdigest(),hashlib.sha256(raw('copied.mkv')).hexdigest())
        ff('-protocol_whitelist','file,pipe','-i','a.mkv','-c:v','libx264','-pix_fmt','yuv420p','-preset','fast','-crf','18','-threads','1','video.mp4')
        stream('video.mp4','codec_name','h264','encode.h264')
        stream('video.mp4','pix_fmt','yuv420p','video.pixel_format')
        ff('-protocol_whitelist','file,pipe','-i','video.mp4','-c','copy','-movflags','+faststart','fast.mp4')
        m=P('fast.mp4').read_bytes()
        check('container.faststart',True,0 < m.find(b'moov') < m.find(b'mdat'))
        fixture_wav(P('audio.wav'),800,8000,2000)
        ff('-protocol_whitelist','file,pipe','-i','a.mkv','-i','audio.wav','-map','1:a:0','-map','0:v:0','-c','copy','both.mkv')
        check('stream.explicit_map',['audio','video'],[q['codec_type'] for q in probe('both.mkv')])
        ff('-protocol_whitelist','file,pipe','-i','both.mkv','-vn','-c:a','pcm_s16le','extract.wav')
        check('audio.extract',['audio'],[q['codec_type'] for q in probe('extract.wav')])
        for idx,(f,expect) in enumerate([(0.25,500),(0.5,1000),(1.5,3000)]):
            p=f'gain{idx}.wav'; ff('-protocol_whitelist','file,pipe','-i','audio.wav','-af',f'volume={f}','-c:a','pcm_s16le',p)
            with wave.open(p,'rb') as w: check('audio.volume',[f,expect],[f,struct.unpack('<h',w.readframes(1))[0]])
        for rate in [16000,32000,48000]:
            p=f'resamp{rate}.wav'; ff('-protocol_whitelist','file,pipe','-i','audio.wav','-af',f'aresample={rate}','-c:a','pcm_s16le',p)
            with wave.open(p,'rb') as w: check('audio.resample',[rate,rate//10],[w.getframerate(),w.getnframes()])
        ff('-protocol_whitelist','file,pipe','-i','audio.wav','-af','pan=stereo|c0=c0|c1=c0','-c:a','pcm_s16le','pan.wav')
        with wave.open('pan.wav','rb') as w: check('audio.pan',[2,2000,2000],[w.getnchannels(),*struct.unpack('<hh',w.readframes(1))])
        ff('-protocol_whitelist','file,pipe','-i','audio.wav','-af','atrim=start_sample=10:end_sample=77,asetpts=PTS-STARTPTS','-c:a','pcm_s16le','trim.wav')
        with wave.open('trim.wav','rb') as w: check('audio.trim',67,w.getnframes())
        ff('-protocol_whitelist','file,pipe','-i','audio.wav','-c:a','flac','out.flac')
        stream('out.flac','codec_name','flac','encode.flac')
        pcm=lambda p: ff('-protocol_whitelist','file,pipe','-i',p,'-c:a','pcm_s16le','-f','s16le','pipe:1')
        check('audio.lossless_roundtrip',hashlib.sha256(pcm('audio.wav')).hexdigest(),hashlib.sha256(pcm('out.flac')).hexdigest())
        ff('-protocol_whitelist','file,pipe','-i','audio.wav','-c:a','aac','-b:a','32k','out.m4a')
        stream('out.m4a','codec_name','aac','encode.aac')
        ff('-protocol_whitelist','file,pipe','-i','audio.wav','-c:a','pcm_s16le','-metadata','title=synthetic local','meta.wav')
        check('container.metadata','synthetic local',probe('meta.wav','format')['tags'].get('title'))
        frame='frame.png'
        ff('-protocol_whitelist','file,pipe','-i','a.mkv','-frames:v','1','-update','1',frame)
        check('image.png_extract',b'\x89PNG\r\n\x1a\n'.hex(),P(frame).read_bytes()[:8].hex())
    finally:
        os.chdir(parent)
result={'engine':'ffmpeg+ffprobe Windows 8.1.1-full_build','binaries_sha256':SHA,'source':'239f2c733de417201d7ad3b3b8b0d9b63285b2b1','script_sha256':sha(P(__file__)),'cases':cases}
(parent/'ffmpeg-prova.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
for op,c in cases.items():
    print(op,sum(x['pass'] for x in c),len(c))
    for x in c:
        if not x['pass']: print('FAIL',x)
print('operations',sum(all(x['pass'] for x in c) for c in cases.values()),len(cases),'checks',sum(sum(x['pass'] for x in c) for c in cases.values()),sum(map(len,cases.values())))
sys.exit(not all(x['pass'] for c in cases.values() for x in c))

