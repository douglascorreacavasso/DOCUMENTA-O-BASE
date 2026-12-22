"""Offline calibration of threshold exceedance in a fictional stress fixture."""
import math

from .coverage import coverage

REGIMES = ('nominal', 'warm', 'saturated')


def wilson(k, n):
    if not n:
        return (0., 1.)
    z = 1.959963984540054
    p = k / n
    den = 1 + z*z/n
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n))/den
    center = (p + z*z/(2*n))/den
    return max(0., center-half), min(1., center+half)


def fit(events):
    """Consume only completed observations; the caller enforces temporal split."""
    counts = {r: [0, 0] for r in REGIMES}
    last = -1
    for clock, regime, hit in events:
        if type(clock) is not int or clock <= last or regime not in counts or hit not in (0, 1):
            raise ValueError('Histórico sintético inválido ou fora de ordem')
        last = clock
        counts[regime][0] += int(hit)
        counts[regime][1] += 1
    return counts, last


def predict(model, clock, regime):
    counts, last = model
    if type(clock) is not int or clock <= last:
        raise ValueError('A previsão deve ser posterior ao último treino')
    if regime not in counts:
        return {'mode':'abstain', 'reason':'regime_inedito'}
    k, n = counts[regime]
    low, high = wilson(k, n)
    if n < 100 or high-low > .17:
        return {'mode':'abstain', 'reason':'observacoes_insuficientes',
                'interval95':[low, high], 'n':n}
    return {'mode':'estimate', 'p_exceedance':(k+.5)/(n+1),
            'interval95':[low, high], 'n':n}


def diagnose_synthetic_batch(hits):
    """Coverage vs 5% nominal, not a decision or automatic approval gate."""
    return coverage(hits)
