#!/usr/bin/env python3
"""PRISMA R2 offline synthetic encoder. No arbitrary media, commands, or cache paths.
Explicit CLI only. Supports one narrow preset; no GUI engine connection.
"""
import argparse,hashlib,json,math,os,shutil,struct,subprocess,time,wave
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FIELDS={'format','resolution','fps','quality','engine','cache','preset','split','color','exposure','roughness','metallic','audio','channel'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def validate_plan(plan):
    if not isinstance(plan,dict) or set(plan)!={'fase','draft','queue'} or plan['fase']!='R1-UI':
        raise ValueError('Expected PRISMA R1 draft')
    d=plan['draft']
    if not isinstance(d,dict) or set(d)-FIELDS:raise ValueError('Unknown draft field')
    if (d.get('format')!='MP4 (H.264)' or d.get('resolution')!='1280 × 720' or d.get('fps')!='24' or d.get('engine')!='CPU'):
        raise ValueError('Only MP4 H.264 / 1280x720 / 24 FPS / CPU verified')
    if not isinstance(d.get('quality'),str) or not d['quality'].isdigit() or not 0<=int(d['quality'])<=100:
        raise ValueError('Quality bound 0-100')
    if d.get('cache')!='E:/PRISMA/Cache':raise ValueError('Do not use arbitrary cache path; demo only')
    q=plan['queue']
    if not isinstance(q,list) or len(q)>20 or any(not isinstance(x,dict) or set(x)!={'name','format','preset'} or not all(isinstance(v,str) and len(v)<=120 for v in x.values()) for x in q):
        raise ValueError('Invalid queue draft; not executed')
    return {'width':1280,'height':720,'fps':24,'crf':round(32-14*int(d['quality'])/100)}
def run(args,timeout=45):
    r=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=timeout,check=False)
    if r.returncode!=0:raise RuntimeError('Encoder failed: '+r.stderr.decode('utf8','replace')[-1000:])
    return r.stdout
def make_fixture(folder):
    w,h=320,180
    for i in range(24):
        cx=160+round(35*math.sin(2*math.pi*i/24))
        buf=bytearray()
        for y in range(h):
            for x in range(w):
                # original geometric design: dark gradient, horizon, moving prism
                r=16+x//15;g=28+y//8;b=48+x//9
                if y>=130 and (x+y)%22<2:r,g,b=45,61,79
                inside=y>=32 and y<=133 and abs(x-cx)<(y-32)*.65
                if inside:
                    edge=abs(abs(x-cx)-(y-32)*.65)<2.3 or y>129
                    r,g,b=(95,234,209) if edge else (115+int(35*math.cos(x*.08)),76+y//4,177-y//6)
                    if abs(x-cx)<2:r,g,b=244,177,125
                buf.extend((r,g,b))
        (folder/f'frame{i:03d}.ppm').write_bytes(f'P6\n{w} {h}\n255\n'.encode()+buf)
    with wave.open(str(folder/'tone.wav'),'wb') as f:
        f.setnchannels(1);f.setsampwidth(2);f.setframerate(48000)
        f.writeframes(b''.join(struct.pack('<h',int(3500*math.sin(2*math.pi*330*i/48000)*min(i/1200,(47999-i)/1200,1))) for i in range(48000)))
def encode(plan,out_name):
    config=validate_plan(plan)
    if not isinstance(out_name,str) or not out_name.startswith('run-') or any(x not in 'abcdefghijklmnopqrstuvwxyz0123456789-' for x in out_name) or len(out_name)>48:
        raise ValueError('Output name must be run-... under current experiment')
    target=ROOT/out_name
    if target.exists():raise FileExistsError('No overwrite')
    ff=shutil.which('ffmpeg');fp=shutil.which('ffprobe')
    if not ff or not fp:raise RuntimeError('FFmpeg or ffprobe unavailable; no install')
    target.mkdir();source=target/'fixture';source.mkdir()
    make_fixture(source)
    out=target/'prisma-demo.mp4'
    t=time.monotonic()
    run([ff,'-hide_banner','-loglevel','error','-nostdin','-n','-framerate','24','-i',str(source/'frame%03d.ppm'),'-i',str(source/'tone.wav'),'-vf','scale=1280:720:flags=lanczos','-c:v','libx264','-threads','2','-c:a','aac','-b:a','96k','-pix_fmt','yuv420p','-crf',str(config['crf']),'-map_metadata','-1','-movflags','+faststart','-shortest',str(out)])
    elapsed=time.monotonic()-t
    meta=json.loads(run([fp,'-v','error','-count_frames','-show_streams','-show_format','-of','json',str(out)]))
    v=[s for s in meta['streams'] if s['codec_type']=='video'];a=[s for s in meta['streams'] if s['codec_type']=='audio']
    if len(v)!=1 or len(a)!=1:raise RuntimeError('Unexpected streams')
    v,a=v[0],a[0]
    verified=v['codec_name']=='h264' and v['width']==1280 and v['height']==720 and v['r_frame_rate']=='24/1' and int(v.get('nb_read_frames','0'))==24 and v['pix_fmt']=='yuv420p' and a['codec_name']=='aac' and a['sample_rate']=='48000' and a['channels']==1 and abs(float(meta['format']['duration'])-1)<.05
    if not verified:raise RuntimeError('Output contract mismatch')
    # Decode all streams separately from the probe, to check actual encoded data.
    run([ff,'-v','error','-nostdin','-i',str(out),'-f','null','-'])
    run([ff,'-v','error','-nostdin','-n','-ss','0.5','-i',str(out),'-frames:v','1',str(target/'decoded-preview.png')])
    receipt={'schema':'prisma.encode-proof/1','scope':'authorial PPM animation + generated PCM sine; synthetic CPU encode only','ui_r1_plan_digest':hashlib.sha256(json.dumps(plan,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),'engine':run([ff,'-version']).decode().splitlines()[0],'config':config,'elapsed_seconds':round(elapsed,6),'output':{'name':out.name,'size_bytes':out.stat().st_size,'sha256':sha(out),'video_codec':v['codec_name'],'width':v['width'],'height':v['height'],'pixel_format':v['pix_fmt'],'fps':v['r_frame_rate'],'frames':int(v['nb_read_frames']),'audio_codec':a['codec_name'],'sample_rate':int(a['sample_rate']),'channels':a['channels'],'duration_seconds':float(meta['format']['duration'])},'source_first_frame_sha256':sha(source/'frame000.ppm'),'source_audio_sha256':sha(source/'tone.wav'),'decoded_preview_sha256':sha(target/'decoded-preview.png'),'decode_confirmed':True,'gpu_used':False,'ui_executor_connected':False}
    (target/'receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf8')
    return receipt
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--plan',required=True);p.add_argument('--run',required=True);args=p.parse_args()
    name=args.plan
    if name!='synthetic-plan.json':raise SystemExit('Only synthetic-plan.json is supported')
    path=ROOT/name
    if path.stat().st_size>65536:raise SystemExit('Plan too large')
    data=json.loads(path.read_text(encoding='utf8'))
    print(json.dumps(encode(data,args.run),indent=2))
