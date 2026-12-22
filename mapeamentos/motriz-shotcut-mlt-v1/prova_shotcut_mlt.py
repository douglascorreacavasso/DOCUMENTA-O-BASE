"""Isolated local Shotcut-packaged MLT renderer test. No application GUI."""
import hashlib,json,os,pathlib,struct,subprocess,sys,tempfile,xml.etree.ElementTree as ET
P=pathlib.Path
root=P(__file__).resolve().parent
shot=P(os.environ['ProgramFiles'])/'Shotcut'
ff=P(os.environ['LOCALAPPDATA'])/'Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin'
binaries={shot/'melt.exe':'2d563b4b14384e4a01041de19ef1d8f98a25458bf586046ebe8d900f3c213b08',shot/'shotcut.exe':'7a4a46eb21b64c26b5780d43bfec1090a271f093a70fb646d4f6994a442e8d01',ff/'ffmpeg.exe':'09948d4cdd0650da6ff5a87577469f2a218dc2615ae379f8f734d24c49de0f73',ff/'ffprobe.exe':'a6618e99bb58869ded3c6f37b53aa1a8d701c3591dbb7b5b317d47369c112be2'}
for exe,h in binaries.items():
    if hashlib.sha256(exe.read_bytes()).hexdigest()!=h:raise RuntimeError('Binary not verified: '+exe.name)
env=dict(os.environ,MLT_REPOSITORY=str(shot/'lib/mlt'),MLT_DATA=str(shot/'share/mlt'),QT_QPA_PLATFORM='offscreen')
profile="""description=MOTRIZ synthetic
frame_rate_num=25
frame_rate_den=1
width=64
height=48
progressive=1
sample_aspect_num=1
sample_aspect_den=1
display_aspect_num=4
display_aspect_den=3
colorspace=709
"""
cases={}
def check(k,a,b):cases.setdefault(k,[]).append({'referencia':a,'observado':b,'passou':a==b})
def run(exe,args,scope=None):
    x=subprocess.run([str(exe),*args],env=scope,cwd=d,timeout=18,capture_output=True,creationflags=subprocess.CREATE_NO_WINDOW)
    if x.returncode:raise RuntimeError((args,x.returncode,x.stderr.decode('utf-8','replace')[:450]))
    return x.stdout
def melt(producers,out,options=(),consumer='avformat', prof='fixture-profile'):
    args=['-profile',prof,*producers,'-consumer',f'{consumer}:{out}']
    if consumer=='avformat':args+=['vcodec=ffv1','acodec=pcm_s16le','real_time=-1','terminate_on_pause=1',*options]
    return run(shot/'melt.exe',args,env)
def probe(p):return json.loads(run(ff/'ffprobe.exe',['-protocol_whitelist','file,pipe','-v','error','-of','json','-count_frames','-show_streams',p]))['streams']
def ffdecode(p,*params):return run(ff/'ffmpeg.exe',['-protocol_whitelist','file,pipe','-nostdin','-hide_banner','-loglevel','error','-i',p,*params,'pipe:1'])
def find(p, field='nb_read_frames'):return probe(p)[0][field]
def colors(file):
    rgb=ffdecode(file,'-an','-pix_fmt','rgb24','-threads','1','-f','rawvideo')
    def name(c):
        r,g,b=c
        if max(c)<20:return 'preto'
        if r-g>100 and r-b>100:return 'vermelho'
        if b-r>100 and b-g>100:return 'azul'
        return 'misto'
    return [name(rgb[i:i+3]) for i in range(0,len(rgb),64*48*3)]
with tempfile.TemporaryDirectory(prefix='mlt-fixture-',dir=root) as td:
    d=P(td);(d/'fixture-profile').write_text(profile,encoding='ascii')
    r=run(shot/'melt.exe',['-version'],env).decode('utf8','replace')
    check('runtime.version',True,'7.37.0' in r)
    melt(['color:red','out=4'],'red.mkv')
    check('producer.color',['vermelho']*5,colors('red.mkv'))
    check('consumer.avformat_ffv1','ffv1',find('red.mkv','codec_name'))
    check('project.profile',[64,48,'25/1'],[find('red.mkv',k) for k in ('width','height','r_frame_rate')])
    for i,(a,b_) in enumerate([(3,7),(1,2),(7,15)]):
        out=f'cut{i}.mkv'; melt(['color:red',f'in={a}',f'out={b_}'],out)
        check('playlist.trim',[a,b_,b_-a+1],[a,b_,int(find(out))])
    melt(['color:red','out=2','color:blue','out=3'],'sequence.mkv')
    check('playlist.append',['vermelho']*3+['azul']*4,colors('sequence.mkv'))
    melt(['color:red','out=2','-blank','2','color:blue','out=3'],'blank.mkv')
    blank=colors('blank.mkv')
    check('playlist.blank',[10,['vermelho']*3,['azul']*4],[len(blank),blank[:3],blank[6:]])
    melt(['color:red','out=5','-track','-blank','2','color:blue','out=2'],'track-gap.mkv')
    check('timeline.blank_passthrough',['vermelho']*3+['azul']*3,colors('track-gap.mkv'))
    pp=ffdecode('blank.mkv','-an','-pix_fmt','rgb24','-threads','1','-f','rawvideo')
    blank_rgb=list(pp[64*48*3*3:64*48*3*3+3])
    melt(['color:red','out=5','-track','color:blue','out=2'],'tracks.mkv')
    check('timeline.track_priority',['azul']*3+['vermelho']*3,colors('tracks.mkv'))
    melt(['color:blue','out=4'],'noaudio.mkv',['an=1'])
    check('consumer.no_audio',['video'],[x['codec_type'] for x in probe('noaudio.mkv')])
    melt(['tone','frequency=440','out=4'],'tone.mkv')
    raw=ffdecode('tone.mkv','-map','0:a:0','-ac','1','-ar','48000','-c:a','pcm_s16le','-f','s16le')
    samples=struct.unpack('<'+'h'*(len(raw)//2),raw)
    crossings=sum(a<=0<b for a,b in zip(samples,samples[1:]))
    check('producer.tone_pcm',[9600,True],[len(samples),86<=crossings<=89])
    melt(['sequence.mkv','in=2','out=4'],'decode.mkv')
    check('producer.media_local',['vermelho','azul','azul'],colors('decode.mkv'))
    melt(['color:red','out=2','color:blue','out=3'],'sequence.mlt',consumer='xml')
    t=ET.parse(d/'sequence.mlt')
    check('consumer.xml_playlist',2,len(t.findall('.//entry')))
    melt(['sequence.mlt'],'xml-return.mkv')
    check('producer.xml_roundtrip',colors('sequence.mkv'),colors('xml-return.mkv'))
    wide=profile.replace('width=64','width=80').replace('display_aspect_num=4','display_aspect_num=5')
    (d/'wide-profile').write_text(wide,encoding='ascii');melt(['color:blue','out=4'],'wide.mkv',prof='wide-profile')
    check('project.profile_override',[80,48],[find('wide.mkv',k) for k in ('width','height')])
out={'versao_shotcut':'26.1.30','runtime_mlt':'7.37.0','gui_executada':False,'script_sha256':hashlib.sha256(P(__file__).read_bytes()).hexdigest(),'binaries_sha256':{k.name:v for k,v in binaries.items()},'casos':cases,'diagnostico_blank_rgb':blank_rgb}
(root/'prova-mlt.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf8')
for k,arr in cases.items():
    print(k,arr)
sys.exit(not all(x['passou'] for arr in cases.values() for x in arr))

