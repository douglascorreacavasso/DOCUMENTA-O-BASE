"""Rolling historical risk forecasts and likelihood-ratio tests."""
from .core import financial, series, integer, InputError

from .coverage import coverage as _coverage

def coverage(hits):
    try:
        return _coverage(hits)
    except ValueError as error:
        raise InputError(str(error)) from error

def backtest(returns,window=60):
    r=series(returns,'Retornos',minimum=40); window=integer(window,'Janela',20,1000)
    if len(r)<window+20 or len(r)*window>5000000: raise InputError('Janela/amostra incompatível ou carga excessiva')
    if any(not -1<x<=10 for x in r): raise InputError('Retorno inválido')
    records=[]
    for i in range(window,len(r)):
        f=financial(r[i-window:i]); loss=-r[i]; v=f['var95_loss']; es=f['es95_loss']; records.append({'index':i,'loss':loss,'var95':v,'es95':es,'hit':int(loss>v)})
    hits=[x['hit'] for x in records]; exceed=[x['loss'] for x in records if x['hit']]
    return {'window':window,'coverage':coverage(hits),'mean_var95':sum(x['var95'] for x in records)/len(records),'mean_es95':sum(x['es95'] for x in records)/len(records),'mean_realized_exceedance':sum(exceed)/len(exceed) if exceed else None,'mean_forecast_es_on_hits':sum(x['es95'] for x in records if x['hit'])/len(exceed) if exceed else None,'records':records,'note':'ES: diagnóstico descritivo, não teste formal de calibração; sem informação futura na janela.'}
