"""Read-only ARGOS cold/learned comparison with seeded reference 2D worlds."""
import json, statistics, sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from argos.world import World, Demo
from argos.campaign_learning import compare, train

def fixture(i,family):
    width=8+i%3
    height=7+i%2
    rows=[['.']*width for _ in range(height)]
    sx,sy=(2,2) if family!='sem_parede' else (1+(i%2),1)
    if family in ('treino','zigue_zague'):
        for x in range(1,width-1):
            y=3+(x+i)%2 if family=='zigue_zague' else 3
            if x!=(i%(width-2))+1:
                rows[y][x]='#'
        rows[height-2][1+i%3]='#'
    if family=='ilha':
        for x,y in ((width//2,1+i%2),(2,4),(width-3,4),(width//2,5)):
            rows[y][x]='#'
    rows[sy][sx]='S'
    rows[height-1][width-1]='G'
    return World((tuple(''.join(r) for r in rows),))

def case(i,family,defect,seed):
    w=fixture(i,family)
    return w,lambda:Demo(w,defect),seed,110

model=train(case(i,'treino','collision',81200+i) for i in range(6))
out={}
for fam,defect in [('zigue_zague','collision'),('ilha','bounds'),('ilha','score'),('sem_parede','none')]:
    rows=[]
    for i in range(6):
        r=compare(model,*case(i,fam,defect,86000+i))
        row={}
        for a in ('baseline','guided'):
            x=r[a]
            assert x['executed_steps']<=110
            faults=sorted({f['code'] for f in x['findings'] if f.get('reproduced')})
            row[a]={'status':x['status'],'passo':x['first_fault_step'],'replay':faults}
            if defect=='none': assert not faults
            else: assert faults
        rows.append(row)
    out[fam+'/'+defect]=rows
stats={}
for key,rows in out.items():
    values=[[r[a]['passo'] for r in rows if r[a]['passo'] is not None] for a in ('baseline','guided')]
    stats[key]={'n':len(rows),'mediana_frio':statistics.median(values[0]) if values[0] else None,
                'mediana_guiado':statistics.median(values[1]) if values[1] else None}
print(json.dumps({'schema':'argos-homologacao-amostra/1','treino':len(model['training']),'estatisticas':stats,'casos':out},ensure_ascii=False,indent=2))

