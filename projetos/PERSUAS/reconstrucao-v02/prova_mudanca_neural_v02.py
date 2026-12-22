"""Synthetic OOD check: a revised technical rule evaluated without retraining."""
import json
import statistics
import sys

from neural_v02 import _backend, _fit, _restore, _rule, _scale, _stat, _stat_p, fixtures

engine=_backend(sys.argv[1])
if engine is None:raise SystemExit('Provide pinned local MNEMOS file')
fs=[[f'{prefix}-{i}' for i in range(n)]
    for prefix,n in [('schema-basic',12),('contrast-document',4),('layout-contract',5)]]
train,val,test=[[(x['familia'],x['features'],x['rotulo']) for x in fixtures(seed,f)]
                for seed,f in zip((91205,92410,93900),fs)]
m=_fit(engine,train,val,test)
net=_restore(engine,m['weights'])
b=_stat(train)

def changed(f):
    # A simulated new document scope with stricter single-flag quotas.
    return int(max(f[k] for k in ('campos_ausentes','links_invalidos','contraste_baixo','inconsistencia'))>=.60)

refs={'neural_congelado':lambda f:net.probability(_scale(f)),
      'regra_anterior':_rule,'estatistico_anterior':lambda f:_stat_p(b,f),
      'regra_nova_predeclarada':lambda f:.9 if changed(f) else .1}
scores={k:statistics.mean((fn(f)-changed(f))**2 for _,f,_ in test) for k,fn in refs.items()}
print(json.dumps({'n':len(test),'labels_changed':sum(changed(f)!=y for _,f,y in test),
                  'brier':scores,'refit_on_changed_rule':False,'promotion':False},indent=2))

