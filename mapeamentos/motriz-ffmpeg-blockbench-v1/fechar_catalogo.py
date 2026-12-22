"""Finalize envelopes; do not run media, just bind original QA evidence."""
import hashlib,json,pathlib,sys
P=pathlib.Path
def h(b):return hashlib.sha256(b).hexdigest()
def pack(v):return json.dumps(v,ensure_ascii=False,separators=(',',':'),sort_keys=True,allow_nan=False).encode('utf-8')
def jl(p,xs):P(p).write_bytes(b''.join(pack(x)+b'\n' for x in xs))
sh=lambda p:h(P(p).read_bytes())
results=json.loads(P('ffmpeg-prova.json').read_bytes())
assert results['script_sha256']==sh('prova_ffmpeg.py')
source=[json.loads(i) for i in P('catalogo-fonte.jsonl').read_text(encoding='utf-8-sig').splitlines()]
catalog={'FFmpeg':[],'Blockbench':[]}; receipts=[]; refs={}
for x in source:
    prog,op=x['programa'],x['operacao']
    tag=f'{prog}:{op}'
    assert tag not in refs
    refs[tag]={'path':x.pop('path'),'git_blob_sha1':x.pop('blob'),'revision':x['origem']['revisao']}
    if prog=='FFmpeg':
        checks=results['cases'][op]
        assert checks and all(c['pass'] and c['expected']==c['observed'] for c in checks)
        r={'programa':prog,'versao':x['versao'],'operacao':op,'upstream':results['source'],'fixture':'sintetica','status':'passou',
           'verificacoes':len(checks),'prova_sha256':sh('ffmpeg-prova.json'),'script_sha256':results['script_sha256'],
           'binaries_sha256':results['binaries_sha256'],'casos_sha256':h(pack(checks))}
        rh=h(pack(r));receipts.append({'sha256':rh,'recibo':r})
        x['evidencia'].update(nivel='teste-funcional',fixture='sintetica',status='passou',verificacoes=len(checks),recibo_sha256=rh)
    catalog[prog].append(x)
assert set(results['cases'])=={x['operacao'] for x in catalog['FFmpeg']}
jl('eventos-ffmpeg.jsonl',catalog['FFmpeg']);jl('eventos-blockbench.jsonl',catalog['Blockbench']);jl('recibos-ffmpeg.jsonl',receipts)
P('referencias-fontes.json').write_bytes(pack(refs)+b'\n')
vectors=[]
for c in results['cases']['audio.volume']:
    f,measured=c['observed']; amplitude=2000
    vectors.append({'operacao':'audio.volume','formula':'entrada * ganho','entradas':{'entrada':amplitude,'ganho':f},
                    'referencia':amplitude*f,'observado':measured,'tolerancia':0,'unidade':'amostra PCM'})
for c in results['cases']['time.setpts']:
    k,measured=c['observed']; interval=0.1
    vectors.append({'operacao':'time.setpts','formula':'k * delta','entradas':{'k':k,'delta':interval},
                    'referencia':k*interval,'observado':measured,'tolerancia':0.000001,'unidade':'s'})
for x in vectors:x['origem_prova_sha256']=sh('ffmpeg-prova.json')
jl('vetores-formulas-ffmpeg.jsonl',vectors)
for p in ('eventos-ffmpeg.jsonl','eventos-blockbench.jsonl','recibos-ffmpeg.jsonl','referencias-fontes.json','vetores-formulas-ffmpeg.jsonl','ffmpeg-prova.json','prova_ffmpeg.py'):
    print(p,P(p).stat().st_size,sh(p))

