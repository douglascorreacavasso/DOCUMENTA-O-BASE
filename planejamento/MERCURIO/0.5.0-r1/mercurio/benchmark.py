"""Evaluate identity-candidate decisions against explicit human labels; not a trained model."""
from .core import match
POSITIVE = {'IDENTIDADE_CANDIDATA', 'MESMO_GTIN_REVISAR', 'MODELO_CANDIDATO', 'MODELO_REVISAR'}


def evaluate(store, pairs, demo=False):
    if not isinstance(pairs,list) or not 1 <= len(pairs) <= 2000:
        raise ValueError('Forneça 1 a 2.000 pares rotulados')
    offers = {(o.source,o.external_id):o for o in store.latest(demo)}
    seen = set(); results = []; tp=fp=tn=fn=0
    for p in pairs:
        if not isinstance(p,dict) or type(p.get('same')) is not bool:
            raise ValueError('Cada par precisa de same booleano')
        keys=[]
        for name in ('left','right'):
            key=p.get(name)
            if not isinstance(key,list) or len(key)!=2 or not all(isinstance(x,str) for x in key):
                raise ValueError('Use [fonte, ID] para left/right')
            k=tuple(key)
            if k not in offers: raise ValueError('Oferta inexistente no ambiente selecionado')
            keys.append(k)
        ident=tuple(sorted(keys))
        if keys[0]==keys[1] or ident in seen: raise ValueError('Par duplicado ou autorreferente')
        seen.add(ident)
        m=match(offers[keys[0]],offers[keys[1]])
        pred=m['classification'] in POSITIVE; actual=p['same']
        if pred and actual: tp+=1
        elif pred: fp+=1
        elif actual: fn+=1
        else: tn+=1
        results.append({'left':keys[0],'right':keys[1],'expected_same':actual,'candidate':pred,'classification':m['classification'],'score':m['score_heuristico']})
    def div(a,b): return round(a/b,6) if b else None
    return {'schema':'mercurio.benchmark.v1','demo':demo,'pairs':len(results),'tp':tp,'fp':fp,'tn':tn,'fn':fn,'precision':div(tp,tp+fp),'recall':div(tp,tp+fn),'f1':div(2*tp,2*tp+fp+fn),'accuracy':div(tp+tn,len(results)),'results':results,'decision':'candidato de identidade, não confirmação'}
