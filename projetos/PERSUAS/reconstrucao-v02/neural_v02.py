"""PERSUAS V0.2: shadow neural document-quality review; never a decision or persuasion."""
import hashlib
import json
import math
import os
from pathlib import Path
import random
import re
import sqlite3
import statistics
from types import ModuleType

FIELDS = ('campos_ausentes','links_invalidos','contraste_baixo','inconsistencia','densidade','estrutura')
BLOB = '4129a041542d25306bed1f1905f0b5781dfb7869'
BACKEND_SHA256 = '03bbd0a08b8e81b6d0b76f6ae0c940bde8537275ed74a97e4aab5badf32d4a72'
UPSTREAM = 'd647f3024962686d57d00c4e1a635a774af4e355'
SCHEMA = 1
CAP = 3000
ID = re.compile(r'[A-Za-z0-9_-]{1,48}\Z')


def _backend(path):
    if not path:
        return None
    try:
        p = Path(path)
        if p.stat().st_size > 20000:
            return None
        b = p.read_bytes()
        if hashlib.sha256(b).hexdigest() != BACKEND_SHA256:
            return None
        if hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest() != BLOB:
            return None
        mod = ModuleType('mnemos_review_v02_pinned')
        exec(compile(b, '<pinned MNEMOS MLP reference>', 'exec'), mod.__dict__)
        return mod
    except (ValueError, TypeError, OSError, ImportError):
        return None


def _canon(o):
    return json.dumps(o, sort_keys=True, separators=(',',':'), allow_nan=False)


def _features(o):
    f=o.get('features')
    if not isinstance(f,dict) or set(f)!=set(FIELDS):
        raise ValueError('Somente indicadores técnicos previstos são aceitos')
    if any(type(f[k]) not in (int,float) or not math.isfinite(f[k]) or not 0<=f[k]<=1 for k in FIELDS):
        raise ValueError('Indicadores devem estar entre 0 e 1')
    return {k:float(f[k]) for k in FIELDS}


def _familia(o):
    v=o.get('familia')
    if not isinstance(v,str) or not ID.fullmatch(v):
        raise ValueError('Família técnica deve ser uma chave curta, sem texto do documento')
    return v


def _scale(f):
    return {k:(2*v-1)*2 for k,v in f.items()}


def _rule(f):
    a,l,c,i,d,s=(f[k] for k in FIELDS)
    severe=max(a,l,c,i) >= .82
    overlap=(c+d)/2 >= .68 or (i+s)/2 >= .72
    return .9 if severe else .76 if overlap else .12


def _stat(rows):
    # Beta-smoothed empirical rate conditional on technical rule bucket.
    bins={x:[0,0] for x in (.9,.76,.12)}
    for _,f,y in rows:
        c=bins[_rule(f)]
        c[0]+=y;c[1]+=1
    return bins


def _stat_p(bins,f):
    k,n=bins[_rule(f)]
    return (k+2)/(n+4)


def _save(net):
    return dict(n=net.n,W=net.W,hb=net.hb,out=net.out,b=net.b)


def _restore(backend,p):
    n=p.get('n')
    if type(n) is not int or not 1<=n<=32 or set(p.get('W',{}))!=set(FIELDS):
        raise ValueError('Artefato de pesos incompatível')
    vals=[p['b']]
    for arr in (p['hb'],p['out'],*(p['W'][k] for k in FIELDS)):
        if type(arr) is not list or len(arr)!=n:
            raise ValueError('Forma de pesos inválida')
        vals.extend(arr)
    if any(type(v) not in (int,float) or not math.isfinite(v) or abs(v)>100 for v in vals):
        raise ValueError('Pesos inválidos')
    s=backend.MLPReference(n);s.W=p['W'];s.hb=p['hb'];s.out=p['out'];s.b=p['b']
    return s


def _fit(backend,train,val,test):
    bins=_stat(train)
    def score(rows,fn):
        return round(statistics.mean((fn(f)-y)**2 for _,f,y in rows),8)
    def measure(rows,net):
        return {'n':len(rows),'neural':score(rows,lambda f:net.probability(_scale(f))),
                'regra':score(rows,_rule),'estatistico':score(rows,lambda f:_stat_p(bins,f))}
    choices=[]
    for dynamic in (False,True):
        net=backend.DynamicMLPReference() if dynamic else backend.MLPReference()
        for ep in range(16):
            sequence=list(train)
            random.Random(2300+ep).shuffle(sequence)
            for _,f,y in sequence:
                net.learn(_scale(f),y)
        choices.append((measure(val,net),dynamic,net))
    v,dyn,chosen=min(choices,key=lambda row:(row[0]['neural'],row[2].n))
    r=measure(test,chosen)
    gate=all(m['neural']+0.005<min(m['regra'],m['estatistico']) for m in (v,r))
    return {'schema':SCHEMA,'engine':BLOB,'hidden':chosen.n,'dynamic':dyn,'growth':getattr(chosen,'growth',[]),
            'validacao':v,'reserva':r,'alternativas_validacao':[dict(x[0],hidden=x[2].n,dynamic=x[1]) for x in choices],
            'gate_sintetico_ou_interno':gate,'promovido':False,'weights':_save(chosen),
            'familias':sorted({r[0] for r in train}),
            'bounds':{k:[min(z[1][k] for z in train),max(z[1][k] for z in train)] for k in FIELDS}}


class NeuralStore:
    def __init__(self, path, backend_path=None):
        self.path=Path(path)
        if self.path.name not in {'neural-v02.sqlite','neural-v02-fixture.sqlite'}:
            raise ValueError('Use somente o banco isolado neural-v02.sqlite')
        self.backend=_backend(backend_path or os.getenv('PERSUAS_MNEMOS_MLP'))
        with self._db() as c:
            c.execute('CREATE TABLE IF NOT EXISTS neural_events (id TEXT PRIMARY KEY, family TEXT NOT NULL, features TEXT NOT NULL, label INTEGER NOT NULL)')
            c.execute('CREATE TABLE IF NOT EXISTS neural_versions (sha TEXT PRIMARY KEY, body TEXT NOT NULL, prior TEXT)')
            c.execute('CREATE TABLE IF NOT EXISTS neural_head (k INTEGER PRIMARY KEY CHECK(k=1), sha TEXT NOT NULL)')

    def _db(self):
        # Autoclosing transaction wrapper; never mutates another PERSUAS database.
        from contextlib import contextmanager, closing
        @contextmanager
        def managed():
            with closing(sqlite3.connect(self.path,timeout=5)) as c, c:
                yield c
        return managed()

    def adicionar(self,obj):
        if not isinstance(obj,dict) or set(obj)!={'id','familia','features','rotulo','confirmado'} or obj.get('confirmado') is not True:
            raise ValueError('Revisão técnica explicitamente confirmada é obrigatória')
        ident=obj['id']; label=obj['rotulo']
        if not isinstance(ident,str) or not ID.fullmatch(ident) or type(label) is not int or label not in (0,1):
            raise ValueError('Identificador abstrato ou rótulo inválido')
        f=_canon(_features(obj));family=_familia(obj)
        row=(family,f,label)
        with self._db() as c:
            c.execute('BEGIN IMMEDIATE')
            prior=c.execute('SELECT family,features,label FROM neural_events WHERE id=?',(ident,)).fetchone()
            if prior:
                if tuple(prior)!=row: raise ValueError('ID já revisado com conteúdo diferente')
                return {'adicionado':False,'duplicado':True}
            if c.execute('SELECT COUNT(*) FROM neural_events').fetchone()[0]>=CAP:
                raise ValueError('Capacidade local de revisão atingida')
            c.execute('INSERT INTO neural_events VALUES (?,?,?,?)',(ident,*row))
        return {'adicionado':True,'duplicado':False}

    def _head(self,c):
        return c.execute('SELECT v.sha,v.body,v.prior FROM neural_head h JOIN neural_versions v USING (sha) WHERE h.k=1').fetchone()

    def status(self):
        with self._db() as c:
            n=c.execute('SELECT COUNT(*) FROM neural_events').fetchone()[0]
            h=self._head(c)
        return {'modo':'sombra' if self.backend and h else 'fallback','backend':self.backend is not None,
                'sha':h[0] if h else None,'revisoes':n,'promovido':False}

    def grafo(self):
        """Metadata-only view; no ID, raw review or document text is exported."""
        with self._db() as c:
            totals=c.execute('SELECT family,COUNT(*) FROM neural_events GROUP BY family ORDER BY family').fetchall()
            h=self._head(c)
        model_id=None; trained=set()
        if h and hashlib.sha256(h[1].encode()).hexdigest()==h[0]:
            try:
                trained=set(json.loads(h[1])['familias']); model_id='neural-v02:'+h[0]
            except (TypeError,KeyError,ValueError):
                pass
        nodes=[{'id':'familia:'+f,'tipo':'familia_tecnica','revisoes':n} for f,n in totals]
        if model_id:
            nodes.append({'id':model_id,'tipo':'candidato_sombra'})
        return {'schema':SCHEMA,'nodes':nodes,'edges':[
            {'from':item['id'],'to':model_id,'tipo':'familia_treino'}
            for item in nodes if model_id and item['tipo']=='familia_tecnica'
            and item['id'][8:] in trained]}

    def ajustar(self):
        if not self.backend:return {'estado':'abstencao','motivo':'mnemos_verificado_ausente'}
        with self._db() as c:
            raw=c.execute('SELECT family,features,label FROM neural_events ORDER BY family,id').fetchall()
        rows=[(fam,json.loads(f),y) for fam,f,y in raw]
        families=sorted({r[0] for r in rows},key=lambda fam:hashlib.sha256(fam.encode()).digest())
        if len(families)<10 or len(rows)<160:
            return {'estado':'abstencao','motivo':'amostra_ou_familias_insuficientes'}
        cut=max(2,len(families)//5)
        parts=[set(families[:-2*cut]),set(families[-2*cut:-cut]),set(families[-cut:])]
        split=[[r for r in rows if r[0] in p] for p in parts]
        if any(len(s)<24 or len({r[2] for r in s})<2 for s in split):
            return {'estado':'abstencao','motivo':'divisao_insuficiente'}
        m=_fit(self.backend,*split)
        m['split']={'treino':sorted(parts[0]),'validacao':sorted(parts[1]),'reserva':sorted(parts[2])}
        body=_canon(m);sha=hashlib.sha256(body.encode()).hexdigest()
        with self._db() as c:
            c.execute('BEGIN IMMEDIATE')
            before=self._head(c)
            c.execute('INSERT OR IGNORE INTO neural_versions VALUES (?,?,?)',(sha,body,before[0] if before else None))
            c.execute('INSERT OR REPLACE INTO neural_head VALUES (1,?)',(sha,))
        return {k:v for k,v in m.items() if k not in ('weights','bounds')} | {'estado':'sombra','sha':sha}

    def prever(self,obj):
        if not isinstance(obj,dict) or set(obj)!={'familia','features'}:
            raise ValueError('Envie apenas família e indicadores técnicos')
        fam=_familia(obj);f=_features(obj)
        base={'modo':'fallback','estado':'abstencao','p_defeito':None,'referencia_tecnica':_rule(f),'promovido':False}
        with self._db() as c:h=self._head(c)
        if not self.backend or not h:return base|{'motivo':'sem_modelo_verificado'}
        if hashlib.sha256(h[1].encode()).hexdigest()!=h[0]:return base|{'motivo':'integridade'}
        try:
            m=json.loads(h[1])
            if m['schema']!=SCHEMA or m['engine']!=BLOB:raise ValueError('esquema')
            if not m['gate_sintetico_ou_interno']:return base|{'motivo':'candidato_inferior_ou_inconclusivo'}
            if fam not in m['familias'] or any(not m['bounds'][k][0]<=v<=m['bounds'][k][1] for k,v in f.items()):
                return base|{'motivo':'fora_do_suporte'}
            p=_restore(self.backend,m['weights']).probability(_scale(f))
            if .43<=p<=.57:return base|{'motivo':'zona_incerta'}
        except (KeyError,TypeError,ValueError):
            return base|{'motivo':'integridade'}
        return {'modo':'sombra','estado':'estimativa','p_defeito':p,'sha':h[0],
                'referencia_tecnica':_rule(f),'promovido':False}

    def rollback(self):
        with self._db() as c:
            c.execute('BEGIN IMMEDIATE')
            h=self._head(c)
            c.execute('DELETE FROM neural_head')
            if h and h[2]:c.execute('INSERT INTO neural_head VALUES (1,?)',(h[2],))
        return self.status()


def fixtures(seed, families, n=64):
    for idx,family in enumerate(families):
        r=random.Random(seed+991*idx)
        for j in range(n):
            f={k:min(.997,max(.003,r.betavariate(1.2+.03*(idx%4),2.0))) for k in FIELDS}
            a,l,c,i,d,s=(f[k] for k in FIELDS)
            # Synthetic verifier fixed before fitting. No feature is a computed result or label.
            y=int(max(a,l,c,i)>=.82 or (c>.46 and d>.51 and c*d>.29) or
                  (i>.44 and s>.37 and i*s>.30) or (s>.72 and a+l>.60))
            yield {'id':family+'-'+str(j),'familia':family,'features':f,'rotulo':y,'confirmado':True}


def benchmark(backend_path=None):
    backend=_backend(backend_path or os.getenv('PERSUAS_MNEMOS_MLP'))
    if not backend:return {'estado':'abstencao','motivo':'mnemos_verificado_ausente'}
    families=[[f'{prefix}-{i}' for i in range(n)]
              for prefix,n in [('schema-basic',12),('contrast-document',4),('layout-contract',5)]]
    ns=[91205,92410,93900]
    split=[[(o['familia'],o['features'],o['rotulo']) for o in fixtures(seed,fam)] for seed,fam in zip(ns,families)]
    m=_fit(backend,*split)
    # Negative control: labels deterministically shuffled within each training family.
    rng=random.Random(20303);broken=[]
    for fam in families[0]:
        rows=[x for x in split[0] if x[0]==fam]; ys=[r[2] for r in rows];rng.shuffle(ys)
        broken.extend((ff,f,y) for (ff,f,_),y in zip(rows,ys))
    trained_bad=_fit(backend,broken,split[1],split[2])
    report={k:v for k,v in m.items() if k not in ('weights','bounds')}
    return report|{'estado':'sombra','treino_n':len(split[0]),'held_out_families':families[2],
                   'controle_rotulos_embaralhados':trained_bad['reserva']['neural'],'seeds':ns,
                   'weights_sha256':hashlib.sha256(_canon(m['weights']).encode()).hexdigest(),'upstream_commit':UPSTREAM}

