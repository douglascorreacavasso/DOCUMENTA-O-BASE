"""Native exact target; separate virtual family/ground-friction/random seed bands."""
import json
import hashlib
import platform
from time import perf_counter
from pathlib import Path

import numpy as np

from genesis.physics import DIM, simulate
from genesis.triage_r08 import SHORT, FULL, MODEL, features, compare

# These are actuation masks, not physical topologies: native edges never change.
TRAIN = [(None,), (0,), (2,), (3,), (4,), (0, 2), (2, 3), (3, 4)]
VALID = [(1,), (4, 5)]
TEST = [(5,), (0, 1), (1, 5), (0, 5)]
FRICTION = {'train': (.3, .55, .8, 1.05, 1.3), 'validation': (.65, .95), 'test': (.42,.72,1.17)}
N, B = 32, 6
ALPHAS = (.1, 1., 10., 100., 1000.)


def batches(masks, seeds, friction_values):
    for k, seed in enumerate(seeds):
        g = np.random.default_rng(seed).uniform(-1, 1, (N, DIM))
        mask = masks[k % len(masks)]
        for edge in mask:
            if edge is not None:
                g[:, edge] = 0.
        friction = friction_values[(k // len(masks)) % len(friction_values)]
        short = simulate(g, 'numpy', SHORT, friction=friction)
        target = simulate(g, 'numpy', FULL, friction=friction)
        yield seed, mask, g, friction, features(g, short, friction), np.array(target['fitness'])


def train(trainset, validset):
    x = np.vstack([b[4] for b in trainset])
    y = np.concatenate([b[5] for b in trainset])
    center, scale = x.mean(0), np.maximum(x.std(0), 1e-9)
    z = (x-center)/scale
    candidates = []
    for alpha in ALPHAS:
        coef = np.linalg.solve(z.T @ z + alpha*np.eye(z.shape[1]), z.T @ (y-y.mean()))
        gap=[]
        for _, _, _, _, f, target in validset:
            order = np.argsort(-((f-center)/scale @ coef), kind='stable')
            anchor = int(f[:, -4].argmax())
            ids = np.r_[anchor, order[order != anchor][:B-1]]
            gap.append(float(target.max()-target[ids].max()))
        candidates.append((float(np.mean(gap)), alpha, coef))
    gap, alpha, coef = min(candidates, key=lambda a: a[:2])
    # Broad empirical bounds for guarded use, established before holdout.
    lo, hi = x.min(0), x.max(0)
    margin = (hi-lo)*.15 + 1e-8
    return {'schema':1,'short':SHORT,'full':FULL,'coef':coef.tolist(),'center':center.tolist(),
            'scale':scale.tolist(),'intercept':float(y.mean()),'lo':(lo-margin).tolist(),
            'hi':(hi+margin).tolist(),'alpha':alpha,'validation_gaps':{str(a):g for g,a,_ in candidates}}


def main():
    trainset = list(batches(TRAIN, range(1000,1040), FRICTION['train']))
    validset = list(batches(VALID, range(2000,2012), FRICTION['validation']))
    MODEL.write_text(json.dumps(train(trainset, validset), indent=2)+'\n')
    rows=[]
    for seed, mask, g, friction, f, target in batches(TEST, range(3000,3024), FRICTION['test']):
        row={'seed':seed,'muted_springs':mask,'friction':friction,'oracle_m':float(target.max())}
        oracle=compare(g,friction=friction,mode='exact')
        assert np.allclose(target,oracle['exact_fitness'],rtol=0,atol=1e-12)
        for mode in ('preview', 'learned'):
            start=perf_counter()
            r=compare(g,budget=B,friction=friction,mode=mode)
            sec=perf_counter()-start
            assert np.allclose(target[r['indices']],r['exact_fitness'],rtol=0,atol=1e-12)
            row[mode]={'regret_m':float(target.max()-r['fitness_m']),
                       'oracle_found':int(r['winner']==target.argmax()),
                       'applied':r['mode'],'fallback':r['fallback'],
                       'full_simulations':len(r['indices']), 'seconds':sec}
        rows.append(row)
    summary={m:{'regret_m':float(np.mean([r[m]['regret_m'] for r in rows])),
                'oracle_found':sum(r[m]['oracle_found'] for r in rows),
                'fallbacks':sum(r[m]['applied']=='exact' for r in rows),
                'full_simulations':sum(r[m]['full_simulations'] for r in rows),
                'mean_seconds':float(np.mean([r[m]['seconds'] for r in rows]))}
             for m in ('preview','learned')}
    print(json.dumps({'summary':summary,'model_sha256':hashlib.sha256(MODEL.read_bytes()).hexdigest(),
                      'python':platform.python_version(),'numpy':np.__version__,
                      'train_batches':40,'validation_batches':12,'holdout_batches':24,'rows':rows},indent=2))


if __name__=='__main__':
    main()
