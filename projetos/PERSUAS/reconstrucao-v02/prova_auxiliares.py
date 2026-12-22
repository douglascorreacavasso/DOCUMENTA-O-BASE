"""Smoke tests opt-in: only known local checkouts and synthetic inputs."""
import argparse, json, sys, tempfile
from pathlib import Path
from contextlib import contextmanager
from hashlib import sha256

@contextmanager
def fonte(p):
    sys.path.insert(0,str(Path(p).resolve()))
    try: yield
    finally: sys.path.pop(0)

def cis(p):
    from PIL import Image,ImageDraw
    with fonte(p), tempfile.TemporaryDirectory() as d:
        import comparar_capturas as cc, diario_aprendizado as da
        path=Path(d); orig=Image.new('RGB',(256,160),'white')
        draw=ImageDraw.Draw(orig);draw.rectangle((28,20,220,38),fill='#182739');draw.rectangle((30,74,170,90),fill='#533481')
        nova=orig.copy();ImageDraw.Draw(nova).rectangle((30,74,170,90),fill='white')
        a,b,c=[str(path/(x+'.png')) for x in ('a','b','c')]
        for img,f in zip((orig,orig,nova),(a,b,c)):img.save(f)
        same=cc.comparar(a,b)['pixels_diferentes_pct']; changed=cc.comparar(a,c)['pixels_diferentes_pct']
        da.PASTA=str(path);da.REDE=str(path/'rede.json');da.REG=str(path/'reg')
        for i in range(3):da.registrar('analise',{'estilo':{'luz':'clara'},'contagem':{'formas':i}})
        summary=da.resumo_rede()
        assert same==0 and changed>0 and summary['eventos']['analise']==3
        return dict(iguais_pct=same,bloco_removido_pct=changed,diario_eventos=3,diario_nos=summary['nos'],
                    escopo='PNG fixture desenhada por script; não é screenshot da GUI; diário isolado.')

def mrc(p):
    import numpy as np
    with fonte(Path(p)/'programa'):
        from ferramentas import padroes_auto as pa
        rng=np.random.default_rng(88)
        x=rng.integers(0,2,(480,4),dtype=bool)
        y=x[:,0]^rng.binomial(1,.12,480).astype(bool)
        r=pa._regras1(dict(X=x,corte=290,alvos={'falha_editorial_sintetica':y}))
        order=sorted(r,key=lambda row:row['p']); first=order[0]
        q=pa._bh([row['p'] for row in r])
        assert len(r)==4 and first['j']==0 and first['kr']/first['nr']>first['base_r']
        return dict(regras=len(r),treino=290,reserva=190,primeiro_indicador_virtual=first['j'],
                    q_descoberta=float(q[first['j']]),taxa_reserva=first['kr']/first['nr'],
                    taxa_base_reserva=first['base_r'],escopo='associação sintética, não causal; sem DB MRC.')

def mnemos(p):
    with fonte(p), tempfile.TemporaryDirectory() as d:
        from mnemos import Engine
        e=Engine(Path(d)/'prova.sqlite')
        scope=('PERSUAS-FIXTURE','qualidade-editorial','v1')
        e.register_passport(*scope,{'fields':{'score':{'unit':'1','min':-2,'max':2}},
              'label_meaning':{'0':'requer revisão técnica','1':'conforme técnica'},'license':'synthetic'})
        for j,split in enumerate(('train','retention','recent')):
            for i in range(60):
                y=i%2; score=(.5+(i%11)/12+j*.08)*(1 if y else -1)
                e.add(*scope,{'score':score},y,split=split,event_id=f'{split}-{i}')
        result=e.train(*scope,'sgd-reference')
        low=e.predict(*scope,{'score':-.88}); high=e.predict(*scope,{'score':.88})
        assert low.get('version') and high.get('version') and low.get('prediction')!=high.get('prediction')
        return dict(eventos_sinteticos=e.stats()['events'],n_train=result.get('n_train'),
              predicao_baixa=low['prediction'],predicao_alta=high['prediction'],
              escopo='backend SGD de referência em SQLite temporário; não é treinamento do PERSUAS real.')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('engine',choices=['cis','mrc','mnemos']);cli.add_argument('source',type=Path);arg=cli.parse_args()
    f={'cis':cis,'mrc':mrc,'mnemos':mnemos}[arg.engine]
    print(json.dumps(f(arg.source),ensure_ascii=True,indent=2))

