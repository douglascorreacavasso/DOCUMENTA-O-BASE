"""Deterministic, offline fixtures; no person, market or live system inputs."""
import json
import random
import statistics

from temis.stress_synthetic_r08 import REGIMES, fit, predict, diagnose_synthetic_batch

P = dict(zip(REGIMES, (.03, .11, .31))) | {'unseen_oscillation': .23}


def batch(seed, start, n, weights, rates):
    rng=random.Random(seed)
    regimes=tuple(weights)
    for clock in range(start,start+n):
        r=rng.choices(regimes, weights=tuple(weights.values()))[0]
        yield clock, r, int(rng.random() < rates[r])


def main():
    train=list(batch(813,0,2400,dict(zip(REGIMES,(.65,.25,.10))),P))
    model=fit(train)
    k,n=sum(x[2] for x in train),len(train)
    pooled=(k+.5)/(n+1)
    results={}
    tests={
        'future_known_mix':list(batch(814,3000,1200,dict(zip(REGIMES,(.20,.35,.45))),P)),
        'future_novel_mixture':list(batch(815,5000,1200,dict.fromkeys(P,.25),P)),
        'future_latent_drift':list(batch(816,7000,1200,dict.fromkeys(REGIMES,1),P|{'warm':.35})),
    }
    for name,events in tests.items():
        accepted=[]
        for clock,r,y in events:
            pred=predict(model,clock,r)
            if pred['mode']=='estimate':
                accepted.append((r,y,pred['p_exceedance']))
        by_regime={r:[] for r in REGIMES}
        for r,y,p in accepted:
            by_regime[r].append((y,p))
        native=diagnose_synthetic_batch([row[2] for row in events])
        results[name]={'n':len(events),'accepted':len(accepted),
            'abstained':len(events)-len(accepted),
            'brier_expert_accepted':statistics.mean((y-p)**2 for _,y,p in accepted),
            'brier_pooled_accepted':statistics.mean((y-pooled)**2 for _,y,_ in accepted),
            'brier_nominal_accepted':statistics.mean((y-.05)**2 for _,y,_ in accepted),
            'native_nominal_coverage':native, 'regimes':{
                r:{'observed':statistics.mean(y for y,_ in e),'estimated':e[0][1],'n':len(e)}
                for r,e in by_regime.items() if e}}
    print(json.dumps({'train_n':n,'train_counts':model[0],'pooled':pooled,'results':results},indent=2))


if __name__=='__main__':
    main()
