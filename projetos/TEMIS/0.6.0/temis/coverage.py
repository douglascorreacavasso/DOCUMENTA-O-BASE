"""Binary-event diagnostic; nominal exceedance target 0.05."""
import math

def _ll(success,total,p):
    return (success*math.log(p) if success else 0.)+((total-success)*math.log1p(-p) if total-success else 0.)
def _maxll(k,n): return _ll(k,n,k/n) if n else 0.
def coverage(hits):
    if len(hits)<20 or any(x not in (0,1) for x in hits): raise ValueError('20 excedências binárias exigidas')
    n=len(hits); k=sum(hits); uc=max(0.,2*(_maxll(k,n)-_ll(k,n,.05)))
    a,b,c,d=(sum((x,y)==(i,j) for x,y in zip(hits,hits[1:])) for i,j in [(0,0),(0,1),(1,0),(1,1)])
    ind=max(0.,2*(_maxll(b,a+b)+_maxll(d,c+d)-_maxll(b+d,n-1)))
    identifiable=bool(a+b and c+d and b+d and a+c)
    return {'n':n,'exceedances':k,'expected':n*.05,'rate':k/n,'kupiec_lr':uc,'kupiec_p':math.erfc(math.sqrt(uc/2)), 'transitions':{'00':a,'01':b,'10':c,'11':d},'christoffersen_ind_lr':ind if identifiable else None,'christoffersen_ind_p':math.erfc(math.sqrt(ind/2)) if identifiable else None,'christoffersen_cc_lr':uc+ind if identifiable else None,'christoffersen_cc_p':math.exp(-(uc+ind)/2) if identifiable else None,'warning':'p-valores assintóticos; amostras pequenas e transições raras limitam potência.'}

