"""FOTRIZ R0: deterministic scheduler simulation. No external execution/installation."""
from copy import deepcopy
from hashlib import sha256
from json import dumps
from collections import defaultdict
import re

ID=re.compile(r'^[A-Za-z0-9][A-Za-z0-9._:-]{0,63}$')
SHA=re.compile(r'^[a-f0-9]{64}$')
RES=('workers','cpu','ram_mb','vram_mb')
def require(ok,msg):
    if not ok:raise ValueError(msg)
def ident(v):return isinstance(v,str) and bool(ID.fullmatch(v))
def hash_ok(v):return isinstance(v,str) and bool(SHA.fullmatch(v))
def integer(v,lo,hi):return type(v) is int and lo<=v<=hi
def digest(v):return sha256(dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
def res(v,limit=10**6):
    require(isinstance(v,dict) and set(v)==set(RES) and all(integer(v[k],0,limit) for k in RES),'resource_invalid')
    require(v['workers']>=1 and v['cpu']>=1 and v['ram_mb']>=1,'resource_invalid')
    return {k:v[k] for k in RES}
def fits(used,new,budget):return all(used[k]+new[k]<=budget[k] for k in RES)
def obj(v,keys):return isinstance(v,dict) and set(v)==set(keys)

def compile_series(spec,catalog):
    require(obj(spec,['series_id','seed','budget','source','stages']) and ident(spec['series_id']) and integer(spec['seed'],0,2**32-1),'series_invalid')
    budget=res(spec['budget']);source=spec['source']
    require(obj(source,['schema','sha']) and ident(source['schema']) and hash_ok(source['sha']),'source_invalid')
    require(isinstance(catalog,list) and 1<=len(catalog)<=128,'catalog_limit')
    caps={}
    for c in catalog:
        require(obj(c,['engine','version','artifact_sha','contract_sha','proof_sha','proof_status','effect','ports','output','resources','duration','retry_safe']) and ident(c['engine']) and ident(c['version']) and all(hash_ok(c[n]) for n in ('artifact_sha','contract_sha','proof_sha')),'catalog_invalid')
        require(c['proof_status'] in ('verified','unverified') and c['effect'] in ('none','external'),'catalog_invalid')
        require(isinstance(c['ports'],dict) and 1<=len(c['ports'])<=8 and all(ident(k) and ident(v) for k,v in c['ports'].items()) and ident(c['output']),'catalog_invalid')
        require(integer(c['duration'],1,1000) and type(c['retry_safe']) is bool,'catalog_invalid')
        r=res(c['resources']);key=c['engine']+'@'+c['version'];require(key not in caps,'catalog_conflict');caps[key]=deepcopy(c)
    stages=spec['stages'];require(isinstance(stages,list) and 1<=len(stages)<=128,'stage_limit');by={}
    for s in stages:
        require(obj(s,['id','lane','capability','inputs','timeout','max_attempts']) and ident(s['id']) and ident(s['lane']) and isinstance(s['capability'],str) and s['id'] not in by,'stage_invalid')
        require(s['id']!='source' and s['capability'] in caps,'capability_missing')
        c=caps[s['capability']];require(c['proof_status']=='verified','proof_missing');require(c['effect']=='none','effect_denied')
        require(fits({k:0 for k in RES},c['resources'],budget),'resource_unsatisfiable')
        require(integer(s['timeout'],1,1000) and integer(s['max_attempts'],1,3),'stage_invalid')
        require(s['max_attempts']==1 or c['retry_safe'],'unsafe_retry')
        require(isinstance(s['inputs'],dict) and set(s['inputs'])==set(c['ports']) and all(ident(v) for v in s['inputs'].values()),'port_binding_invalid')
        by[s['id']]={'stage':deepcopy(s),'cap':deepcopy(c)}
    for ref in by.values():
        s,c=ref['stage'],ref['cap']
        for port,dep in s['inputs'].items():
            require(dep=='source' or dep in by,'dependency_missing')
            typ=source['schema'] if dep=='source' else by[dep]['cap']['output']
            require(typ==c['ports'][port],'type_mismatch')
    # Validate DAG without executing any worker.
    indegree={k:len({v for v in x['stage']['inputs'].values() if v!='source'}) for k,x in by.items()}
    successors=defaultdict(list)
    for k,x in by.items():
        for p in set(x['stage']['inputs'].values())-{'source'}:successors[p].append(k)
    ready=sorted(k for k,v in indegree.items() if not v);order=[]
    while ready:
        k=ready.pop(0);order.append(k)
        for x in sorted(successors[k]):
            indegree[x]-=1
            if indegree[x]==0:ready.append(x);ready.sort()
    require(len(order)==len(by),'cycle_detected')
    compiled={'schema':'fotriz.sim.plan/1','series_id':spec['series_id'],'seed':spec['seed'],'budget':budget,'source':deepcopy(source),'stages':by,'order':order}
    return {'plan':compiled,'plan_sha':digest(compiled)}

def checkpoint(plan):
    require(obj(plan,['plan','plan_sha']) and digest(plan['plan'])==plan['plan_sha'],'plan_tampered')
    p=deepcopy(plan['plan'])
    state={'schema':'fotriz.sim.checkpoint/1','plan_sha':plan['plan_sha'],'now':0,
          'tasks':{k:{'status':'pending','attempts':0,'output':None,'lease':None} for k in p['order']},
          'events':[],'cache':{},'peak':{k:0 for k in RES},'lane_cursor':0}
    return seal(state)

def seal(s):return {'state':deepcopy(s),'checkpoint_sha':digest(s)}
def open_checkpoint(p,cp):
    require(obj(p,['plan','plan_sha']) and digest(p['plan'])==p['plan_sha'],'plan_tampered')
    require(obj(cp,['state','checkpoint_sha']) and digest(cp['state'])==cp['checkpoint_sha'] and cp['state'].get('plan_sha')==p['plan_sha'],'checkpoint_tampered')
    s=deepcopy(cp['state']);require(set(s['tasks'])==set(p['plan']['stages']),'checkpoint_shape')
    # Hash is consistency only; authoritative host must authenticate saved state.
    return s

def parents(p,s,k):
    ref=p['stages'][k];out={}
    for port,dep in ref['stage']['inputs'].items():
        out[port]=p['source'] if dep=='source' else s['tasks'][dep]['output']
    return out
def key(p,s,k):
    c=p['stages'][k]['cap'];return digest({'artifact':c['artifact_sha'],'contract':c['contract_sha'],'version':c['version'],'seed':p['seed'],'inputs':parents(p,s,k)})
def active_resources(p,s):
    out={k:0 for k in RES}
    for k,t in s['tasks'].items():
        if t['status']=='running':
            for n in RES:out[n]+=p['stages'][k]['cap']['resources'][n]
    return out
def event(s,k,kind,**kw):
    s['events'].append({'at':s['now'],'stage':k,'kind':kind,**kw})
    require(len(s['events'])<=2048,'event_limit')

def simulate(plan,cp=None,outcomes=None,stop_at=None):
    """Simulate fixed declared outcomes, no subprocesses. Fixture outcomes: stage->[fail|ok|bad_schema]."""
    p=plan['plan'];s=open_checkpoint(plan,cp or checkpoint(plan))
    outcomes=outcomes or {};require(isinstance(outcomes,dict) and set(outcomes)<=set(p['stages']) and all(isinstance(v,list) and len(v)<=3 and all(x in ('ok','fail','bad_schema') for x in v) for v in outcomes.values()),'fixture_invalid')
    if stop_at is not None:require(integer(stop_at,s['now'],10**7),'stop_invalid')
    while True:
        # Complete due leases before dispatching.
        for k,t in s['tasks'].items():
            if t['status']!='running' or t['lease']['end']>s['now']:continue
            r=p['stages'][k];l=t['lease'];a=t['attempts'];kind=outcomes.get(k,[])
            verdict='timeout' if l['timeout'] else kind[a-1] if a<=len(kind) else 'ok'
            if verdict=='ok':
                out={'schema':r['cap']['output'],'sha':digest({'fixture_key':l['key'],'schema':r['cap']['output']})}
                t.update(status='verified',output=out,lease=None);s['cache'][l['key']]=deepcopy(out)
                event(s,k,'verified',attempt=a,key=l['key'],output_sha=out['sha'])
            elif a<r['stage']['max_attempts'] and r['cap']['retry_safe']:
                t.update(status='pending',lease=None);event(s,k,'retry',attempt=a,reason=verdict)
            else:t.update(status='failed',lease=None);event(s,k,'failed',attempt=a,reason=verdict)
        # Propagate failure to descendants without fictitious completion.
        changed=True
        while changed:
            changed=False
            for k,t in s['tasks'].items():
                if t['status']=='pending' and any(v!='source' and s['tasks'][v]['status'] in ('failed','blocked') for v in p['stages'][k]['stage']['inputs'].values()):
                    t['status']='blocked';event(s,k,'blocked',reason='parent_failed');changed=True
        if stop_at is not None and s['now']>=stop_at:return seal(s)
        pending=[k for k,t in s['tasks'].items() if t['status']=='pending' and all(v=='source' or s['tasks'][v]['status']=='verified' for v in p['stages'][k]['stage']['inputs'].values())]
        lanes=sorted({p['stages'][k]['stage']['lane'] for k in pending})
        if lanes:
            n=s['lane_cursor']%len(lanes);lanes=lanes[n:]+lanes[:n]
            # Round robin across ready lanes, then stable stage IDs.
            buckets={l:sorted(k for k in pending if p['stages'][k]['stage']['lane']==l) for l in lanes};pending=[]
            while any(buckets.values()):
                for l in lanes:
                    if buckets[l]:pending.append(buckets[l].pop(0))
        events_before=len(s['events'])
        used=active_resources(p,s)
        for k in pending:
            t=s['tasks'][k];r=p['stages'][k];c=r['cap'];ck=key(p,s,k)
            cached=s['cache'].get(ck)
            if cached is not None and cached['schema']==c['output'] and hash_ok(cached['sha']):
                t.update(status='verified',output=deepcopy(cached));event(s,k,'cache_hit',key=ck,output_sha=cached['sha']);continue
            if any(t2['status']=='running' and t2['lease']['key']==ck for t2 in s['tasks'].values()):continue
            if not fits(used,c['resources'],p['budget']):continue
            for n in RES:used[n]+=c['resources'][n];s['peak'][n]=max(s['peak'][n],used[n])
            t['attempts']+=1;dt=min(c['duration'],r['stage']['timeout'])
            t['status']='running';t['lease']={'key':ck,'start':s['now'],'end':s['now']+dt,'timeout':c['duration']>r['stage']['timeout']}
            event(s,k,'reserved',attempt=t['attempts'],key=ck)
        if lanes and len(s['events'])>events_before:s['lane_cursor']+=1
        if all(t['status'] in ('verified','failed','blocked') for t in s['tasks'].values()):return seal(s)
        running=[t['lease']['end'] for t in s['tasks'].values() if t['status']=='running']
        if running:
            target=min(running)
            s['now']=min(target,stop_at) if stop_at is not None else target
        elif any(t['status']=='pending' and all(v=='source' or s['tasks'][v]['status']=='verified' for v in p['stages'][k]['stage']['inputs'].values()) for k,t in s['tasks'].items()):
            continue
        else:raise ValueError('no_progress')

def convergence(baseline,candidate,*,min_gain=.01):
    """Numeric, independent synthetic gate; lower error is better; no promotion."""
    for x in (baseline,candidate):
        require(obj(x,['error','regression','proof_sha','holdout_sha']) and type(x['error']) in (int,float) and 0<=x['error']<=1e6 and type(x['regression']) is bool and hash_ok(x['proof_sha']) and hash_ok(x['holdout_sha']),'gate_invalid')
    require(baseline['holdout_sha']==candidate['holdout_sha'] and baseline['proof_sha']!=candidate['proof_sha'],'proof_incompatible')
    require(type(min_gain) in (int,float) and min_gain>0,'gate_invalid')
    gain=baseline['error']-candidate['error'];accepted=not candidate['regression'] and gain>=min_gain
    return {'verdict':'candidate_for_review' if accepted else 'baseline_preserved','gain':gain,'promotion_authorized':False,'proof_sha':candidate['proof_sha']}
