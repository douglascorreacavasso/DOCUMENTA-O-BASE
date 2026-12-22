"""Experimental product-identity ranking. No data collection, imports or merges."""
import json
import math
import re
from pathlib import Path
from .core import match,norm,gtin

SCHEMA='mercurio.identity-rank.v1'
FEATURES=('same_gtin','same_brand','same_model','same_variant','same_unit','both_condition',
          'lexical_jaccard','sequence_native','same_measurements','has_conflict')
MEASURE=re.compile(r'(?<![a-z0-9])([0-9]{1,6}(?:[.,][0-9]+)?)\s*(gb|tb|ml|mah|kg|mm|cm|hz|un|l|g|w)(?![a-z])',re.I)

def measures(title):
    return {(u.lower(),float(v.replace(',','.'))) for v,u in MEASURE.findall(title)}

def values(a,b):
    native=match(a,b); conflicts=list(native['conflicts'])
    aa,bb=measures(a.title),measures(b.title)
    for u in {x[0] for x in aa}&{x[0] for x in bb}:
        if {v for unit,v in aa if unit==u}!={v for unit,v in bb if unit==u}:
            conflicts.append('medida_literal_incompativel:'+u)
    sa,sb=set(norm(a.title).split()),set(norm(b.title).split())
    def same(f):
        x,y=norm(getattr(a,f)),norm(getattr(b,f))
        return bool(x and x!='unknown' and x==y)
    try:ident=bool(a.gtin and b.gtin and gtin(a.gtin)==gtin(b.gtin))
    except ValueError:
        ident=False;conflicts.append('gtin_malformado')
    xs=[float(ident),*(float(same(f)) for f in ('brand','model','variant','unit','condition')),
        len(sa&sb)/max(1,len(sa|sb)),native['similaridade_textual'],float(bool(aa and aa==bb)),
        float(bool(conflicts))]
    return xs,conflicts,native


def sigmoid(z):return 1/(1+math.exp(-max(-35.,min(35.,z))))

def load_model(path):
    path=Path(path)
    if path.stat().st_size>12_000:raise ValueError('Modelo excede o limite local.')
    m=json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(m,dict) or m.get('schema')!=SCHEMA or m.get('features')!=list(FEATURES) or m.get('scope')!='synthetic_demo':
        raise ValueError('Modelo sem contrato de teste reconhecido.')
    w=m.get('weights')
    good=lambda x:type(x) in (int,float) and math.isfinite(x)
    if not isinstance(w,list) or len(w)!=len(FEATURES)+1 or not all(good(x) and abs(x)<100 for x in w):
        raise ValueError('Pesos inválidos.')
    if not good(m.get('threshold')) or not 0<m['threshold']<=1:
        raise ValueError('Limiar inválido.')
    return m


def assess(a,b,m):
    if not a.demo or not b.demo:raise ValueError('Modelo sintético bloqueado para ofertas reais.')
    xs,conflicts,native=values(a,b)
    if conflicts:
        return {'confidence':0.,'decision':'blocked_conflict','conflicts':conflicts,'native':native}
    w=m['weights']; score=sigmoid(w[0]+sum(x*v for x,v in zip(xs,w[1:])))
    # Declared variant and pack must match, even if title/model/GTIN is impressive.
    enough=bool(xs[3] and xs[4] and xs[5] and (xs[0] or (xs[1] and xs[2]) or xs[6]>=.62))
    status='candidate_review' if enough and score>=m['threshold'] else 'abstain'
    return {'confidence':score,'decision':status,'conflicts':[],'native':native,
            'certainty_scope':'synthetic_only_not_confirmed'}


def rank_pairs(ref, offers, m):
    """One shared ordering and near-tie abstention for CLI and benchmark."""
    out=[{'source':o.source,'id':o.external_id,**assess(ref,o,m)} for o in offers]
    positions={'candidate_review':0,'abstain':1,'blocked_conflict':2}
    out.sort(key=lambda r:(positions[r['decision']],-r['confidence'],r['source'],r['id']))
    if len(out)>1 and out[0]['decision']==out[1]['decision']=='candidate_review' and out[0]['confidence']-out[1]['confidence']<.03:
        for row in out:
            if row['decision']=='candidate_review':row['decision']='abstain';row['reason']='near_tie'
    return out

def rank_store(store,source,external_id,model_path,limit=20,*,demo):
    if demo is not True:raise ValueError('Use --demo com dados explicitamente de demonstração.')
    if type(limit) is not int or not 1<=limit<=50:raise ValueError('Limite 1–50.')
    m=load_model(model_path)
    offers=store.latest(demo=True)
    if len(offers)>5000:raise ValueError('Limite experimental: 5.000 ofertas.')
    ref=next((o for o in offers if o.source==source and o.external_id==external_id),None)
    if ref is None:raise ValueError('Oferta de demonstração não encontrada.')
    out=rank_pairs(ref,[o for o in offers if o.source!=source],m)
    return {'schema':SCHEMA,'scope':'synthetic_demo','automerged':False,
            'decisao':'Sugestão para revisão, sem confirmação de identidade.','matches':out[:limit]}
