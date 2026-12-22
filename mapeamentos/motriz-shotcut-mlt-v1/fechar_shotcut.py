import hashlib,json,pathlib
P=pathlib.Path
P0=P('prova-mlt.json')
full=P0.read_bytes()
proof=json.loads(full)
assert proof['gui_executada'] is False and proof['runtime_mlt']=='7.37.0'
def pack(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def out(p,x):P(p).write_bytes(b'\n'.join(map(pack,x))+b'\n')
ops=[json.loads(v) for v in P('catalogo-shotcut.jsonl').read_text('utf-8-sig').splitlines()]
r=[]
for x in ops:
    if x['programa']!='Shotcut.MLT':continue
    k=x['operacao']; a=proof['casos'][k]
    assert all(z['passou'] and z['referencia']==z['observado'] for z in a)
    rc={'programa':x['programa'],'versao':x['versao'],'operacao':k,'upstream':'7.37.0','shotcut_package':'26.1.30','fixture':'sintetica','status':'passou','verificacoes':len(a),'prova_sha256':sha(full),'script_sha256':proof['script_sha256'],'binaries_sha256':proof['binaries_sha256'],'casos_sha256':sha(pack(a))}
    h=sha(pack(rc));r.append({'sha256':h,'recibo':rc})
    x['evidencia'].update(nivel='teste-funcional',fixture='sintetica',status='passou',verificacoes=len(a),recibo_sha256=h)
assert len(ops)==38 and len(r)==14 and set(proof['casos'])-{'runtime.version'}=={z['recibo']['operacao'] for z in r}
out('eventos-shotcut.jsonl',[x for x in ops if x['programa']=='Shotcut'])
out('eventos-shotcut-mlt.jsonl',[x for x in ops if x['programa']=='Shotcut.MLT'])
out('recibos-shotcut-mlt.jsonl',r)
out('vetores-formula-trim.jsonl',[{'operacao':'playlist.trim','formula':'fim - inicio + 1','entradas':{'inicio':x['observado'][0],'fim':x['observado'][1]},'observado':x['observado'][2],'referencia':x['observado'][1]-x['observado'][0]+1,'tolerancia':0,'origem_prova_sha256':sha(full)} for x in proof['casos']['playlist.trim']])
for name in ('eventos-shotcut.jsonl','eventos-shotcut-mlt.jsonl','recibos-shotcut-mlt.jsonl','vetores-formula-trim.jsonl','prova-mlt.json'):
    print(name,sha(P(name).read_bytes()))

