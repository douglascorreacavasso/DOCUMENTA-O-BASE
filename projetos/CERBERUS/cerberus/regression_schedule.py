"""Local audit-order experiment for three functional validators, never a release gate."""
import json
import re
import uuid
from pathlib import Path
from .core import now, gate, result
from .validators import validate

CONTROLS={'metrics':3,'persistence':1,'mesh':3}
FAMILIES={'geometria','persistencia','monitoramento'}
SCOPE='regression-schedule/1'
CAP=96

def _manifest(d):
    if not isinstance(d,dict) or d.get('family') not in FAMILIES:
        raise ValueError('Família funcional inválida')
    p=d.get('project')
    if not isinstance(p,str) or not re.fullmatch(r'[-a-zA-Z0-9_]{1,64}',p):
        raise ValueError('ID de projeto inválido')
    checked=[]
    controls=d.get('controls')
    if not isinstance(controls,list) or not 1<=len(controls)<=3:
        raise ValueError('Checklist de um a três controles')
    for c in controls:
        if not isinstance(c,dict) or set(c)!={'type','values'} or c['type'] not in CONTROLS:
            raise ValueError('Controle fora do escopo funcional')
        values=c['values']; kind=c['type']
        if not isinstance(values,list) or len(values)!=CONTROLS[kind] or any(
           type(v) not in (str,int,float) or len(str(v))>350 for v in values):
            raise ValueError('Parâmetros inválidos')
        if not isinstance(values[0],str) or not values[0]:
            raise ValueError('Informe arquivo local')
        checked.append((kind,values))
    if len(checked)!=len({k for k,_ in checked}):raise ValueError('Controles duplicados')
    return p,d['family'],checked

def _history(store,project):
    import sqlite3
    with sqlite3.connect(store.db) as db:
        rows=db.execute('SELECT id,report FROM runs WHERE project<>? ORDER BY rowid DESC LIMIT ?', (project,CAP)).fetchall()
    root=(store.home/'runs').resolve()
    result=[]
    for ident,path in rows:
        try:
            p=Path(path).resolve()
            if not p.is_relative_to(root) or p!=root/ident/'report.json' or p.stat().st_size>2_000_000:continue
            row=json.loads(p.read_text(encoding='utf-8'))
            if row.get('scope')==SCOPE and row.get('id')==ident:result.append(row)
        except (OSError,ValueError,TypeError):continue
    return result

def schedule(d,store,policy='contextual'):
    project,family,controls=_manifest(d)
    if policy not in ('default','historical','contextual'):raise ValueError('Política inválida')
    history=_history(store,project); hits={}; seen={}; plan=[]
    selected=[x[0] for x in controls]
    sample=[r for r in history if policy!='contextual' or r.get('family')==family]
    # One latest eligible observation per other project/control; avoid prolific histories dominating.
    for row in sample:
        pr=row.get('project')
        for r in row.get('outcomes',[]):
            k=r.get('type');s=r.get('outcome')
            if k not in selected or s not in ('found_failure','no_observed_failure') or (pr,k) in seen:continue
            seen[pr,k]=True
            hits.setdefault(k,[0,0])
            hits[k][0]+=1;hits[k][1]+=s=='found_failure'
    for k,_ in controls:
        n,f=hits.get(k,[0,0])
        plan.append({'type':k,'prior':(f+1)/(n+2) if n>=3 else None,'support':n})
    if policy!='default':
        # Keep controls with insufficient evidence in their original slots; order observed controls only.
        eligible=iter(sorted((p for p in plan if p['prior'] is not None),key=lambda x:-x['prior']))
        plan=[next(eligible) if p['prior'] is not None else p for p in plan]
    return project,family,controls,plan

def run(d,store,policy='contextual'):
    project,family,controls,plan=schedule(d,store,policy)
    index=dict(controls); outcomes=[]; all_rows=[]; first=None
    for i,p in enumerate(plan,1):
        kind=p['type']
        try:
            r=validate(kind,index[kind])
            rows=[{**x,'id':kind+':'+x['id']} for x in r['results']]
            # Learn only whether executed deterministic checks observed failure.
            done=[x for x in rows if x['required'] and x['status'] in ('PASS','FAIL')]
            if any(x['status']=='FAIL' for x in done):
                outcome='found_failure';first=i if first is None else first
            elif done:outcome='no_observed_failure'
            else:outcome='partial'
        except (OSError,ValueError,TypeError,IndexError,RuntimeError) as exc:
            outcome='partial';rows=[result(kind+':erro','INTEGRIDADE','ERROR',type(exc).__name__)]
        outcomes.append({'type':kind,'outcome':outcome})
        all_rows.extend(rows)
    return {'schema':1,'id':uuid.uuid4().hex,'created':now(),'project':project,'scope':SCOPE,
            'family':family,'policy':policy,'plan':plan,'outcomes':outcomes,'first_fail_at':first,
            'results':all_rows,'status':gate(all_rows),
            'note':'Somente ordem experimental. Todas as verificações informadas foram tentadas. Não autoriza release.'}
