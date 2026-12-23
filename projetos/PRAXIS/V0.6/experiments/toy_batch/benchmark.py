import json,hashlib,time,sys,pathlib
from praxis.toy_batch import json_call
ROOT=pathlib.Path(__file__).parent
P=json.loads((ROOT/'protocol.json').read_text())
def req(split,enabled):
    batches=[]
    for i,s in enumerate(P[split]['scenes']):
        seed=P[split]['seed']+i*100
        for off,count in [(0,3),(1,3),(0,3)]:
            batches.append({'scene':s,'revision':0,'seed':seed+off,'count':count})
    batches.append({'scene':P[split]['scenes'][0],'revision':1,'seed':P[split]['seed'],'count':1})
    return {'schema':'praxis.toy-summary-batch/1','origin':'synthetic-toy','experimental':enabled,'batches':batches}
def cold(enabled):
    return {'schema':'praxis.toy-summary-batch/1','origin':'synthetic-toy','experimental':enabled,'batches':[{'scene':P['cold_control']['scene'],'revision':0,'seed':P['cold_control']['seed'],'count':P['cold_control']['count']}]}
def call(d):
    start=time.perf_counter();r=json.loads(json_call(json.dumps(d)));return time.perf_counter()-start,r
def run(split):
    rows=[];coldrows=[]
    repeats=P['repeats'] if split=='holdout' else 1
    for i in range(repeats):
        by={}
        for x in P['order'][i].split('-'):by[x]=call(req(split,x=='B'))
        a,b=by['A'],by['B']
        rows.append({'A_s':a[0],'B_s':b[0],'equal':a[1]['results']==b[1]['results'],'A_cache':a[1]['cache'],'B_cache':b[1]['cache'],'last_revision_equal':a[1]['results'][-1]==b[1]['results'][-1],'abstentions':sum(not y['verified'] for z in a[1]['results'] for y in z['results'])})
        if split=='holdout':
            byc={}
            for x in P['order'][i].split('-'):byc[x]=call(cold(x=='B'))
            ca,cb=byc['A'],byc['B'];coldrows.append({'A_s':ca[0],'B_s':cb[0],'equal':ca[1]['results']==cb[1]['results'],'B_cache':cb[1]['cache']})
    a=sum(x['A_s'] for x in rows);b=sum(x['B_s'] for x in rows)
    cold_ratio=sum(x['B_s'] for x in coldrows)/sum(x['A_s'] for x in coldrows) if coldrows else None
    expected_misses=4*len(P[split]['scenes'])+1
    gates={'all_results_identical':all(x['equal'] for x in rows+coldrows),'all_abstentions_identical':all(x['equal'] and x['abstentions']>0 for x in rows),'total_candidate_ratio_at_most':b<=.8*a,'cold_candidate_ratio_at_most':cold_ratio is not None and cold_ratio<=1.2 and all(x['B_cache']['hits']==0 for x in coldrows),'invalidation_miss_and_equal':all(x['last_revision_equal'] and x['B_cache']['misses']==expected_misses for x in rows),'no_hardware':True}
    return {'split':split,'protocol_sha256':hashlib.sha256((ROOT/'protocol.json').read_bytes().replace(b'\r\n',b'\n')).hexdigest(),'runs':rows,'cold_runs':coldrows,'total_A_s':a,'total_B_s':b,'speedup':a/b,'cold_ratio':cold_ratio,'gate':gates if split=='holdout' else None,'passed':all(gates.values()) if split=='holdout' else None,'promoted':False}
if __name__=='__main__':
    split=sys.argv[1];r=run(split);(ROOT/(split+'-result.json')).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))