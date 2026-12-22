"""Offline benchmark; split by disjoint synthetic families and brands."""
import json,random,math,argparse,time
from pathlib import Path
from statistics import mean
from mercurio.core import Offer, match
from mercurio.benchmark import POSITIVE
from mercurio.advanced import link
from mercurio.identity_rank import SCHEMA,FEATURES,values,sigmoid,rank_pairs

SPLITS={
 'train': [('fonte','w'),('filtro','ml'),('camera','gb'),('ssd','tb')],
 'validation': [('router','hz'),('balanca','kg')],
 'test': [('cabo','cm'),('monitor','hz'),('cartucho','ml'),('receptor','w')],
}

def checksum(intval):
    s=f'{intval:012d}'
    return s+str((-sum(int(c)*(3 if i%2==0 else 1) for i,c in enumerate(reversed(s))))%10)

def fixtures(split,n_per=40):
    offset={'train':10000,'validation':20000,'test':30000}[split]
    qs=[]
    for family_index,(family,unit) in enumerate(SPLITS[split]):
        for j in range(n_per):
            number=offset+family_index*100+j; r=random.Random(number)
            brand=f'Zeta{number//5}'
            model=f'JX{r.randrange(210,900)}X'
            cap=r.choice((32,64,128,256,512))
            g=checksum(500000000000+number)
            title=f'{family} {brand} {model} profissional {cap}{unit} compacto grafite'
            a=dict(source='labA',external_id=str(number),title=title,currency='BRL',price='1',observed_at='2026-01-01T00:00:00Z',
              brand=brand,model=model,gtin=g if j%4==0 else '',category=family,variant='grafite',condition='new',unit='1 peça',demo=True)
            A=Offer.parse(a)
            tokens=[family,brand,model,'grafite','profissional',f'{cap}{unit}']
            r.shuffle(tokens)
            yes={**a,'source':'labB','external_id':str(number)+'yes','title':' '.join(tokens)}
            if j%3==0:yes.update(brand='',model='')
            if j%11==0:yes['unit']=''
            # No-match queries: never insert the known counterpart.
            entries=[] if j%7==0 else [(yes,True)]
            for k in range(7):
                no={**a,'source':'labB','external_id':f'{number}n{k}','gtin':'','title':f'{family} {brand} unidade grafite modelo {model} {cap}{unit}'}
                if k==0:no.update(model=model+'B',title=title+' série plus')
                if k==1:no.update(variant='prata',title=title.replace('grafite','prata'))
                if k==2:no.update(model='',title=title.replace(f'{cap}{unit}',f'{cap+22}{unit}'))
                if k==3:no.update(brand='',model='',variant='',unit='',title=title+' foto')
                if k==4:no.update(brand='',model='',title=f'{family} profissional novo grafite série compacta {cap}{unit}')
                if k==5:no.update(gtin=checksum(600000000000+number),title=title+' catálogo')
                if k==6:
                    # Side-grade: same templated title and declared fields but reference says no.
                    # Deliberately irreducible for exact cases; ranking must abstain when ambiguous.
                    no.update(title=title if j%11==0 else title.replace(model,f'ST{number}'),brand='',model='')
                entries.append((no,False))
            r.shuffle(entries)
            qs.append((family,A,[(Offer.parse(b),same) for b,same in entries]))
    return qs

def examples(qs):
    for f,a,entries in qs:
        for b,y in entries:
            v,c,native=values(a,b)
            yield v,c,y

def fit(rows):
    rows=[(v,float(y)) for v,c,y in rows if not c];w=[0.]*(1+len(FEATURES))
    for t in range(350):
        g=[0.]*len(w)
        for x,y in rows:
            z=sigmoid(w[0]+sum(v*t for v,t in zip(w[1:],x)))-y
            g[0]+=z
            for j,v in enumerate(x,1):g[j]+=z*v
        lr=.55/(1+t/350)
        w=[a-lr*(b/len(rows)+(.001*a if j else 0)) for j,(a,b) in enumerate(zip(w,g))]
    return w

def metrics(labels,scores,positives):
    tp=sum(y and p for y,p in zip(labels,positives)); fp=sum(not y and p for y,p in zip(labels,positives))
    fn=sum(y and not p for y,p in zip(labels,positives)); tn=len(labels)-tp-fp-fn
    return dict(tp=tp,fp=fp,fn=fn,tn=tn,precision=tp/max(1,tp+fp),recall=tp/max(1,tp+fn),
                coverage=(tp+fp)/len(labels),brier=mean((q-y)**2 for y,q in zip(labels,scores)))

def review_query(a,entries,m,method):
    if method=='native':
        scored=[(y,match(a,b)) for b,y in entries]
        return sorted([(bool(x['classification'] in POSITIVE),x['score_heuristico'],y) for y,x in scored],reverse=True,key=lambda z:(z[0],z[1]))
    if method=='fallback':
        scored=link([a,*[b for b,_ in entries]],backend='fallback')
        return sorted([(r['candidate'],r['score'] if not match(a,entries[r['right']-1][0])['conflicts'] else 0.,entries[r['right']-1][1]) for r in scored['pairs']],reverse=True,key=lambda z:(z[0],z[1]))
    labels={(b.source,b.external_id):y for b,y in entries}
    return [(r['decision']=='candidate_review',r['confidence'],labels[(r['source'],r['id'])])
            for r in rank_pairs(a,[b for b,_ in entries],m)]


def evaluate(qs,m,method):
    labels=[];scores=[];flags=[];match_queries=0;top1=0;first_review_tp=0;first_review_fp=0;dq=[]
    for fam,a,entries in qs:
        seq=review_query(a,entries,m,method); matched=any(y for _,y in entries)
        match_queries+=matched
        top1+=matched and seq[0][2]
        ok,conf,y=seq[0]; first_review_tp+=ok and y;first_review_fp+=ok and not y
        labels.extend(y for _,_,y in seq);scores.extend(s for _,s,_ in seq);flags.extend(p for p,_,_ in seq)
        dq.append({'family':fam,'fixture':a.external_id,'exists':matched,'correct_first':bool(y),'review_first':bool(ok)})
    return {**metrics(labels,scores,flags),'query_top1':top1,'queries_with_match':match_queries,
            'first_review_tp':first_review_tp,'first_review_fp':first_review_fp,'per_query':dq}

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    train,val,test=(fixtures(split) for split in SPLITS)
    sets=[{a.brand for f,a,b in q} for q in (train,val,test)]
    assert not (sets[0]&sets[1] or sets[1]&sets[2] or sets[0]&sets[2])
    m={'schema':SCHEMA,'features':list(FEATURES),'scope':'synthetic_demo','weights':fit(examples(train)),'threshold':1.}
    # Fixed threshold selected ONLY in validation; retire if minimum precision unsupported.
    findings=[]
    for i in range(55,100):
        m['threshold']=i/100
        v=evaluate(val,m,'learned')
        if v['precision']>=.92 and v['tp']>=15:findings.append((v['recall'],v['precision'],m['threshold']))
    m['threshold']=max(findings)[2] if findings else 1.
    report={'scope':'synthetic only','splits':SPLITS,'brands':[len(x) for x in sets],
      'threshold':m['threshold'],'val_learned':evaluate(val,m,'learned'),
      'test':{k:evaluate(test,m,k) for k in ('native','fallback','learned')}}
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'modelo.json').write_text(json.dumps(m,indent=2)+'\n')
    (a.out/'resultado.json').write_text(json.dumps(report,indent=2)+'\n')
    print({k:{kk:vv for kk,vv in v.items() if kk!='per_query'} for k,v in report['test'].items()})
if __name__=='__main__':main()
