"""Experimental exact-recheck queue for fictional four-mass sprites only."""
import json
from pathlib import Path

import numpy as np

from .physics import DIM, simulate

SHORT, FULL = 240, 600
MODEL = Path(__file__).with_name('triage_r08_model.json')


def features(g, preview, friction):
    return np.column_stack((g, abs(g[:, :6]), preview['fitness'],
                            np.log1p(preview['work']), np.array(preview['contacts']) / SHORT,
                            np.full(len(g), friction)))


def compare(genomes, *, friction=.8, budget=6, mode='exact', model=MODEL):
    """Never changes evolve(); returns only exact native fitness of evaluated finalists."""
    g = np.asarray(genomes, dtype=float)
    if mode not in {'exact', 'preview', 'learned'}:
        raise ValueError('Modo inválido')
    if not isinstance(budget, int) or isinstance(budget, bool) or budget < 1:
        raise ValueError('Orçamento inválido')
    n = len(g)
    ids = np.arange(n)
    used, reason = 'exact', ''
    if mode != 'exact' and n > budget:
        short = simulate(g, 'numpy', SHORT, friction=friction)
        scores = np.asarray(short['fitness'])
        if mode == 'preview':
            ids = np.argsort(-scores, kind='stable')[:budget]
            used = 'preview'
        else:
            try:
                m = json.loads(Path(model).read_text())
                if m['schema'] != 1 or m['short'] != SHORT or m['full'] != FULL:
                    raise ValueError('modelo incompatível')
                f = features(g, short, friction)
                def vector(key):
                    a = np.asarray(m[key], dtype=float)
                    if a.shape != (f.shape[1],) or not np.isfinite(a).all():
                        raise ValueError('pesos inválidos')
                    return a
                lo, hi, center, scale, coef = map(vector, ('lo', 'hi', 'center', 'scale', 'coef'))
                if (scale <= 0).any() or not np.isfinite(float(m['intercept'])):
                    raise ValueError('escala ou intercepto inválido')
                if ((f < lo) | (f > hi)).any() or budget < 2:
                    raise ValueError('fora do suporte ou orçamento insuficiente')
                pred = (f-center) / scale @ coef + m['intercept']
                if not np.isfinite(pred).all():
                    raise ValueError('predição inválida')
                # Reserve a finalist for the best native short-run score.
                order = np.argsort(-pred, kind='stable')
                anchor = int(np.argmax(scores))
                ids = np.r_[anchor, order[order != anchor][:budget-1]]
                used = 'learned'
            except (OSError, ValueError, KeyError, TypeError) as exc:
                reason = str(exc)
    exact = simulate(g[ids], 'numpy', FULL, friction=friction)
    winner = int(np.argmax(exact['fitness']))
    return {'mode': used, 'fallback': reason, 'indices': ids.tolist(),
            'exact_fitness': exact['fitness'], 'winner': int(ids[winner]),
            'fitness_m': exact['fitness'][winner],
            'short_evaluations': n if mode != 'exact' and n > budget else 0}
