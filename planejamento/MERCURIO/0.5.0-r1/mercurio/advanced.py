"""Optional engines. Scores are candidate evidence, never identity confirmation."""
import math
from collections import Counter
from pathlib import Path
from .core import norm, match
from .engines import text_evidence


def link(offers, backend='auto', threshold=.80):
    """Cross-source pairs only; no destructive merges. Splink 4 uses untrained priors."""
    if backend not in ('auto','splink','fallback') or not 0 < threshold <= 1:
        raise ValueError('Backend ou limiar inválido')
    if len(offers)>500: raise ValueError('Máximo 500 registros por lote de linkagem')
    if len({o.demo for o in offers})>1: raise ValueError('Ambientes misturados')
    if len({(o.source,o.external_id) for o in offers})!=len(offers): raise ValueError('IDs duplicados')
    reason=None
    if backend!='fallback':
        try:
            from splink import DuckDBAPI, Linker, SettingsCreator
            import splink.comparison_library as cl
            import pandas as pd
        except ImportError as e:
            if backend=='splink': raise
            reason=str(e)
        else:
            groups={}
            for i,o in enumerate(offers):
                groups.setdefault(o.source,[]).append(dict(unique_id=str(i),title=norm(o.title) or None,brand=norm(o.brand) or None,model=norm(o.model) or None,gtin=o.gtin or None))
            if len(groups)<2: return {'engine':'Splink 4','pairs':[],'calibrated':False}
            # Explicit illustrative priors, NOT learned from the evaluation labels.
            def exact(field):
                return cl.ExactMatch(field).configure(m_probabilities=[.85,.15],u_probabilities=[.02,.98])
            comparisons=[cl.JaroWinklerAtThresholds('title',[.95,.85,.65]).configure(m_probabilities=[.30,.20,.30,.15,.05],u_probabilities=[.001,.004,.025,.17,.8]),exact('brand'),exact('model'),exact('gtin')]
            settings=SettingsCreator(link_type='link_only',comparisons=comparisons,blocking_rules_to_generate_predictions=['1=1'],probability_two_random_records_match=.01)
            l=Linker([pd.DataFrame(v) for v in groups.values()],settings,DuckDBAPI(),input_table_aliases=[f's{i}' for i in range(len(groups))])
            df=l.inference.predict(threshold_match_probability=0).as_pandas_dataframe()
            pairs=[]
            for r in df.itertuples():
                i,j=int(r.unique_id_l),int(r.unique_id_r); a,b=offers[i],offers[j]
                if a.source==b.source: continue
                score=float(r.match_probability); conflicts=match(a,b)['conflicts']
                pairs.append(dict(left=i,right=j,score=score,candidate=score>=threshold and not conflicts))
            return {'engine':'Splink 4 (priors not calibrated)','pairs':pairs,'calibrated':False}
    pairs=[]
    for i,a in enumerate(offers):
        for j in range(i+1,len(offers)):
            b=offers[j]
            if a.source==b.source: continue
            m=match(a,b); score=text_evidence(a.title,b.title)['score']
            if m['classification'] in {'IDENTIDADE_CANDIDATA','MESMO_GTIN_REVISAR','MODELO_CANDIDATO','MODELO_REVISAR'}: score=max(score,.95)
            pairs.append(dict(left=i,right=j,score=score,candidate=score>=threshold and not m['conflicts']))
    return {'engine':'text heuristic (fallback)','reason':reason,'pairs':pairs,'calibrated':False}


def text_vector(text,dimensions=1024):
    import hashlib
    v=[0.0]*dimensions
    s=norm(text); words=s.split(); features=words+[s[i:i+3] for i in range(max(0,len(s)-2))]
    for f in features: v[int.from_bytes(hashlib.blake2b(f.encode(),digest_size=8).digest(),'little')%dimensions]+=1
    return v


def image_vector(path):
    from PIL import Image,ImageOps
    with Image.open(path) as im:
        if im.width*im.height>20_000_000: raise ValueError('Imagem grande demais')
        im=ImageOps.exif_transpose(im).convert('RGB').resize((32,32))
        hist=im.histogram(); return [float(sum(hist[i:i+16])) for i in range(0,768,16)]


def rank(vectors,query,k=5,backend='auto'):
    if backend not in ('auto','faiss','fallback') or type(k) is not int or k<1 or not vectors: raise ValueError('Consulta inválida')
    def unit(v):
        if len(v)!=len(query) or not v or any(not math.isfinite(x) for x in v): raise ValueError('Vetor inválido')
        n=math.sqrt(sum(x*x for x in v)); return [x/n for x in v] if n else [0.0]*len(v)
    a=[unit(v) for v in vectors]; q=unit(query); k=min(k,len(a)); reason=None
    if backend!='fallback':
        try: import faiss; import numpy as np
        except ImportError as e:
            if backend=='faiss': raise
            reason=str(e)
        else:
            ix=faiss.IndexFlatIP(len(q)); ix.add(np.asarray(a,dtype='float32')); scores,ids=ix.search(np.asarray([q],dtype='float32'),k)
            return {'engine':'FAISS IndexFlatIP','hits':[(int(i),float(s)) for i,s in zip(ids[0],scores[0])]}
    scores=[sum(x*y for x,y in zip(v,q)) for v in a]
    return {'engine':'cosine exact fallback','reason':reason,'hits':sorted(enumerate(scores),key=lambda t:(-t[1],t[0]))[:k]}


class ClipVectors:
    """Requires local weights; no implicit model downloads. Same joint space for text/images."""
    def __init__(self,checkpoint,model='ViT-B-32'):
        import open_clip,torch
        if not Path(checkpoint).is_file(): raise ValueError('Forneça pesos locais compatíveis')
        self.torch=torch; self.model,_,self.preprocess=open_clip.create_model_and_transforms(model,pretrained=str(Path(checkpoint).resolve()),device='cpu'); self.model.eval(); self.tokenizer=open_clip.get_tokenizer(model)
    def text(self,texts):
        with self.torch.inference_mode(): return self.model.encode_text(self.tokenizer(texts)).float().cpu().tolist()
    def images(self,paths):
        from PIL import Image,ImageOps
        tensors=[]
        for p in paths:
            with Image.open(p) as im:
                if im.width*im.height>20_000_000: raise ValueError('Imagem grande demais')
                tensors.append(self.preprocess(ImageOps.exif_transpose(im).convert('RGB')))
        with self.torch.inference_mode(): return self.model.encode_image(self.torch.stack(tensors)).float().cpu().tolist()


def main():
    import argparse,json
    from .core import Store
    p=argparse.ArgumentParser(description='MERCÚRIO: linkagem e busca especializadas')
    p.add_argument('--backend',choices=['auto','fallback','splink','faiss'],default='auto')
    sp=p.add_subparsers(dest='cmd',required=True)
    l=sp.add_parser('link');l.add_argument('--db',required=True);l.add_argument('--demo',action='store_true');l.add_argument('--threshold',type=float,default=.8)
    t=sp.add_parser('text');t.add_argument('--db',required=True);t.add_argument('--demo',action='store_true');t.add_argument('query');t.add_argument('--top',type=int,default=5);t.add_argument('--checkpoint')
    im=sp.add_parser('image');im.add_argument('query');im.add_argument('images',nargs='+');im.add_argument('--top',type=int,default=5);im.add_argument('--checkpoint');im.add_argument('--text-query',action='store_true')
    a=p.parse_args()
    if a.cmd in ('link','text'):
        if not Path(a.db).is_file():p.error('Banco existente obrigatório')
        s=Store(a.db)
        try:offers=s.latest(a.demo)
        finally:s.close()
        if a.cmd=='link':
            result=link(offers,backend=a.backend,threshold=a.threshold)
            result['records']=[{'source':o.source,'id':o.external_id,'title':o.title} for o in offers]
        else:
            if not offers:p.error('Catálogo vazio')
            titles=[o.title for o in offers]
            if a.checkpoint:
                model=ClipVectors(a.checkpoint);vectors=model.text(titles);query=model.text([a.query])[0];embedding='OpenCLIP'
            else:vectors=[text_vector(x) for x in titles];query=text_vector(a.query);embedding='lexical fallback'
            result=rank(vectors,query,k=a.top,backend=a.backend);result['embedding']=embedding;result['hits']=[{'source':offers[i].source,'id':offers[i].external_id,'title':titles[i],'score':score} for i,score in result['hits']]
    else:
        if a.checkpoint:
            model=ClipVectors(a.checkpoint);vectors=model.images(a.images);query=(model.text([a.query]) if a.text_query else model.images([a.query]))[0];embedding='OpenCLIP'
        elif a.text_query:p.error('Texto para imagem exige OpenCLIP e checkpoint local; fallback não é multimodal')
        else:vectors=[image_vector(x) for x in a.images];query=image_vector(a.query);embedding='RGB histogram fallback'
        result=rank(vectors,query,k=a.top,backend=a.backend);result['embedding']=embedding;result['hits']=[{'path':a.images[i],'score':score} for i,score in result['hits']]
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
