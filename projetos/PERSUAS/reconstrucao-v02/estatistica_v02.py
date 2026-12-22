"""PERSUAS V0.2: revisão de experimentos agregados/sintéticos, sem dependências."""
from math import erfc, isfinite, sqrt
from statistics import NormalDist

MAX_COUNT = 10_000_000
NORM = NormalDist()


def _number(x, minimum, maximum, field):
    if type(x) not in (float, int) or not minimum <= x <= maximum or not isfinite(x):
        raise ValueError(f"{field} fora dos limites")
    return float(x)


def _count(x, field):
    if type(x) is not int or not 0 <= x <= MAX_COUNT:
        raise ValueError(f"{field} deve ser inteiro de 0 a {MAX_COUNT}")
    return x


def _config(obj, name, default, lo, hi):
    return _number(obj.get(name,default),lo,hi,name)


def _id(value, seen):
    if not isinstance(value,str) or not 1 <= len(value.strip()) <= 64 or not value.isprintable():
        raise ValueError("Rótulo de cenário inválido")
    t=value.strip()
    if t in seen: raise ValueError("Rótulo de cenário duplicado")
    seen.add(t)
    return t


def _rows(obj,key,lo,hi):
    if not isinstance(obj,dict): raise ValueError("Objeto JSON esperado")
    if obj.get("origem")!="sintetica": raise ValueError("Declare origem sintetica; esta bancada nao aceita fontes reais")
    x=obj.get(key)
    if not isinstance(x,list) or not lo<=len(x)<=hi or any(not isinstance(r,dict) for r in x):
        raise ValueError(f"{key}: informe de {lo} a {hi} objetos")
    return x


def _unit(n,ok):
    if ok>n or n==0: raise ValueError("Amostra zero ou sucessos acima da amostra")
    return n,ok


def _p(z):
    return erfc(abs(z)/sqrt(2))


def _wilson(n,k,z):
    q=k/n
    d=1+z*z/n
    m=(q+z*z/(2*n))/d
    half=z*sqrt(q*(1-q)/n+z*z/(4*n*n))/d
    return max(0,m-half), min(1,m+half)


def _diff(a_n,a_ok,b_n,b_ok,z):
    a,b=a_ok/a_n,b_ok/b_n
    al,au=_wilson(a_n,a_ok,z); bl,bu=_wilson(b_n,b_ok,z)
    return b-a, sqrt((b-bl)**2+(au-a)**2), sqrt((bu-b)**2+(a-al)**2)


def _ci(d,l,u):
    return [max(-1.0,d-l),min(1.0,d+u)]


def _sparse(a_n,a_ok,b_n,b_ok):
    n=a_n+b_n
    k=a_ok+b_ok
    return min(a_n*k/n,b_n*k/n,a_n*(n-k)/n,b_n*(n-k)/n)<5


def _holm(ps):
    active=sorted((i,p) for i,p in enumerate(ps) if p is not None)
    active.sort(key=lambda x:x[1])
    # Preserve the size of the prespecified family even if a test abstains.
    m=len(ps)
    adjusted=[None]*m
    last=0.0
    for j,(i,p) in enumerate(active):
        last=max(last,min(1.0,(m-j)*p))
        adjusted[i]=last
    return adjusted


def _allocation(a_n,b_n,ratio):
    total=a_n+b_n
    expected=total*ratio
    e2=total-expected
    return None if min(expected,e2)<5 else _p((b_n-expected)/sqrt(total*ratio*(1-ratio)))


def _endpoint(rows,alpha,minimum):
    """Pooled diagnostic and stratified standardization using total stratum weights."""
    z=NORM.inv_cdf(1-alpha/2)
    total=sum(a+b for a,_,b,_ in rows)
    sa,sao,sb,sbo=map(sum,zip(*rows))
    pooled,l,u=_diff(sa,sao,sb,sbo,z)
    effect=lo=hi=score=var=0.0
    matched=[]
    for a,k,b,j in rows:
        n=a+b; w=n/total
        d,l0,u0=_diff(a,k,b,j,z)
        effect+=w*d
        lo+=(w*l0)**2
        hi+=(w*u0)**2
        case=_sparse(a,k,b,j) or min(a,b)<minimum
        exp=b*(k+j)/n
        v=a*b*(k+j)*(n-k-j)/(n*n*(n-1))
        score+=j-exp
        var+=v
        matched.append({"delta":d,"ic":_ci(d,l0,u0),"p":None if case or v<=0 else _p((j-exp)/sqrt(v))})
    ps=_holm([m["p"] for m in matched])
    for m,p in zip(matched,ps):m["p_holm"]=p
    sparse=any(m["p"] is None for m in matched)
    return {"delta":effect,"ic":_ci(effect,sqrt(lo),sqrt(hi)),
            "p":None if sparse or var<=0 else _p(score/sqrt(var)),
            "delta_bruto":pooled,"ic_bruto":_ci(pooled,l,u),
            "inversao_sinal":pooled*effect<0 and min(abs(pooled),abs(effect))>1e-12,
            "estratos":matched,"n":total,"amostra_insuficiente":sparse}


def avaliar_experimento(obj):
    """Diferença B−A, com atribuição declarada e controle placebo opcional."""
    rows=_rows(obj,"estratos",1,20)
    alpha=_config(obj,"alpha",0.05,0.001,0.20)
    ratio=_config(obj,"fracao_esperada_b",0.50,0.05,0.95)
    margin=_config(obj,"efeito_minimo",0.02,0,0.50)
    tol=_config(obj,"equivalencia_placebo",0.10,0.001,0.50)
    minimum=obj.get("minimo_por_braco",30)
    if type(minimum)is not int or not 10<=minimum<=100_000: raise ValueError("minimo_por_braco inválido")
    rand=obj.get("randomizacao_declarada",False)
    require=obj.get("exigir_placebo",True)
    if type(rand)is not bool or type(require)is not bool: raise ValueError("Use verdadeiro/falso nos indicadores")
    ids=[];seen=set();data=[];plac=[];a_all=b_all=0
    for x in rows:
        ids.append(_id(x.get("estrato"),seen))
        a,k=_unit(_count(x.get("a_n"),"a_n"),_count(x.get("a_ok"),"a_ok"))
        b,j=_unit(_count(x.get("b_n"),"b_n"),_count(x.get("b_ok"),"b_ok"))
        data.append((a,k,b,j));a_all+=a;b_all+=b
        has_a="placebo_a_ok"in x;has_b="placebo_b_ok"in x
        if has_a!=has_b: raise ValueError("Placebo exige contagens nas duas variantes")
        if has_a:
            _,pa=_unit(a,_count(x["placebo_a_ok"],"placebo_a_ok"))
            _,pb=_unit(b,_count(x["placebo_b_ok"],"placebo_b_ok"))
            plac.append((a,pa,b,pb))
    if plac and len(plac)!=len(data): raise ValueError("Placebo deve cobrir todos os estratos")
    main=_endpoint(data,alpha,minimum)
    for r,id_ in zip(main["estratos"],ids): r["estrato"]=id_
    alloc=[_allocation(a_all,b_all,ratio),*[_allocation(a,b,ratio) for a,_,b,_ in data]]
    # The global and one-stratum check are identical; do not count it twice.
    q=_holm(alloc[:1] if len(data)==1 else alloc)
    if len(data)==1:q=q*2
    srm=None if any(x is None for x in q) else any(x < alpha for x in q)
    allocation={"fracao_esperada_b":ratio,"global":{"p":alloc[0],"p_holm":q[0]},
                "estratos":[{"estrato":n,"p":p,"p_holm":h} for n,p,h in zip(ids,alloc[1:],q[1:])],
                "srm_detectado":srm}
    reasons=[]
    if not rand:reasons.append("randomizacao_nao_declarada")
    if srm is True:reasons.append("desequilibrio_de_alocacao")
    if srm is None:reasons.append("amostra_insuficiente_para_srm")
    if main["amostra_insuficiente"]:reasons.append("estratos_esparsos")
    placebo={"estado":"ausente"}
    if plac:
        pp=_endpoint(plac,alpha,minimum)
        for r,id_ in zip(pp["estratos"],ids): r["estrato"]=id_
        # Bonferroni intervals for review of every stratum as well as the mixture.
        zsim=NORM.inv_cdf(1-alpha/(2*(1+len(plac))))
        per=[]; low=high=0.0
        for a,k,b,j in plac:
            val,ll,uu=_diff(a,k,b,j,zsim)
            per.append(_ci(val,ll,uu))
            wt=(a+b)/pp["n"];low+=(wt*ll)**2;high+=(wt*uu)**2
        l,u=_ci(pp["delta"],sqrt(low),sqrt(high))
        local_equiv=all(-tol < it[0] and it[1] < tol for it in per)
        confounded=pp["p"] is not None and (
            (pp["p"]<alpha and abs(pp["delta"])>=tol) or any(
                e["p_holm"] is not None and e["p_holm"]<alpha and abs(e["delta"])>=tol for e in pp["estratos"]
            )
        )
        support=pp["p"] is not None and -tol < l < u < tol and local_equiv
        placebo={**pp,"margem":tol,"ic_simultaneo_global":[l,u],"ic_simultaneos_por_estrato":per,"estado":
                 "sinal_material" if confounded else "compatibilidade_dentro_da_margem" if support else "inconclusivo"}
        if confounded:reasons.append("placebo_deslocado")
        elif require and not support:reasons.append("placebo_inconclusivo")
    elif require:reasons.append("placebo_ausente")
    l,u=main["ic"]
    detected=main["p"] is not None and main["p"]<alpha and (l>margin or u<-margin)
    return {"estado":"abster" if reasons else "diferenca_detectada" if detected else "inconclusivo",
            "motivos":reasons,"alpha":alpha,"efeito_minimo":margin,"srm":allocation,
            "principal":main,"placebo":placebo,"randomizacao_declarada":rand,
            "escopo":"agregado_sintetico",
            "limites":["Randomização é metadado, não inferida nem provada por SRM.",
                       "CMH assintótico e diferença padronizada pela mistura observada; nenhuma recomendação operacional.",
                       "Intervalos aproximados Wilson/Newcombe e MOVER; insuficiência ou SRM bloqueiam a conclusão."]}


def avaliar_deriva(obj):
    """Compara cada período independente ao primeiro, com Holm."""
    rows=_rows(obj,"periodos",2,30)
    alpha=_config(obj,"alpha",0.05,0.001,0.20)
    margin=_config(obj,"efeito_minimo",0.02,0,0.50)
    z=NORM.inv_cdf(1-alpha/2)
    data=[];seen=set()
    for x in rows:
        ident=_id(x.get("periodo"),seen)
        n,k=_unit(_count(x.get("n"),"n"),_count(x.get("ok"),"ok"))
        data.append((ident,n,k))
    ref,a,k=data[0];outs=[];raw=[]
    for name,b,j in data[1:]:
        d,l,u=_diff(a,k,b,j,z)
        n=a+b; pooled=(k+j)/n
        p=None if min(a,b)<30 or _sparse(a,k,b,j) else _p(d/sqrt(pooled*(1-pooled)*(1/a+1/b)))
        raw.append(p)
        outs.append({"periodo":name,"delta":d,"ic":_ci(d,l,u),"p":p})
    for out,p in zip(outs,_holm(raw)):
        l,u=out["ic"]
        out["p_holm"]=p
        out["estado"]="abster" if p is None else "mudanca_detectada" if p<alpha and (l>margin or u<-margin) else "inconclusivo"
    found=any(x["estado"]=="mudanca_detectada" for x in outs)
    valid=sum(x["estado"]!="abster" for x in outs)
    return {"estado":"mudanca_detectada" if found else "inconclusivo" if valid else "abster",
            "referencia":ref,"comparacoes":outs,"n_validas":valid,"alpha":alpha,"efeito_minimo":margin,
            "escopo":"agregado_sintetico",
            "limites":["Assume agregados independentes, definição da medida estável e primeiro período fixo.",
                       "Não concluir ausência de deriva a partir de teste inconclusivo.",
                       "Valores-p Holm; os intervalos individuais são descritivos."]}
