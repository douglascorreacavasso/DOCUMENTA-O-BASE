"""Toy virtual summary batches; no hardware interfaces, no new route algorithm."""
import hashlib,json,sys
from collections import OrderedDict
from dataclasses import replace
from pathlib import Path
from . import core
CORE_PIN='d21faa1bcab5f82c065075a3be50109d84003169531563381a94343b95e90113'
# Fixed artificial virtual scenes only, no custom coordinates or physical inputs through API.
SCENES={
    'dev_clear':core.Scene('toy-dev-clear',(.39,.34),(.31,.48)),
    'dev_block':core.Scene('toy-dev-block',(.44,.22),(.29,.48),(core.Circle(.29,.48,.032),)),
    'arch':core.Scene('toy-arch',(.43,.27),(-.31,.49),(core.Circle(.24,.52,.041),)),
    'cross':core.Scene('toy-cross',(.29,.38),(.55,.32),(core.Circle(.10,.45,.05),)),
    'plain':core.Scene('toy-plain',(.49,.35),(.33,.60)),
    'out':core.Scene('toy-out',(.4,.28),(1.22,.37)),
    'blocked':core.Scene('toy-blocked',(.54,.15),(.24,.55),(core.Circle(.24,.55,.02),)),
}
def signed_source():
    try:return hashlib.sha256(Path(core.__file__).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==CORE_PIN
    except OSError:return False
def scene(name,revision):
    if type(name) is not str or name not in SCENES or type(revision) is not int or revision not in (0,1):raise ValueError('Cena toy fixa e revisão 0/1 exigidas')
    s=SCENES[name]
    return replace(s,target=(s.target[0]+.011,s.target[1]-.007)) if revision else s
def _key(s,seed):
    # Complete immutable tuple, exact binary float representation, no quantization.
    f=lambda seq:tuple(float(x).hex() for x in seq)
    return (CORE_PIN,s.name,f(s.source),f(s.target),tuple(f(o) for o in s.obstacles),float(s.radius).hex(),f(s.initial),f(s.lengths),seed)
def _freeze(p):
    return (tuple(tuple(q) for q in p.approach),tuple(tuple(q) for q in p.transfer),p.strategy,p.seed)
def _thaw(x):return core.Plan(list(x[0]),list(x[1]),x[2],x[3])
def _summary(p,s,seed):
    if not core.verify(p,s):return {'seed':seed,'verified':False,'error':'Verificador nativo recusou'}
    return {'seed':seed,'verified':True,'length':p.length(),'strategy':p.strategy}
class ToyBatch:
    def __init__(self,enabled=False,limit=32):
        if type(enabled) is not bool or type(limit) is not int or not 1<=limit<=32:raise ValueError('Configuração inválida')
        self.enabled=enabled and signed_source();self.limit=limit;self.cache=OrderedDict()
        self.hits=self.misses=self.evictions=self.invalidations=0
    def clear(self):self.cache.clear()
    def _store(self,key,x):
        self.cache[key]=x;self.cache.move_to_end(key)
        if len(self.cache)>self.limit:self.cache.popitem(last=False);self.evictions+=1
    def query(self,s,seed):
        if type(s) is not core.Scene or type(seed) is not int or not 0<=seed<=1000000:raise ValueError('Consulta toy inválida')
        # Only approved virtual fixed catalog and its controlled revision.
        if s not in [scene(k,r) for k in SCENES for r in (0,1)]:raise ValueError('Cena externa não permitida')
        key=_key(s,seed)
        if self.enabled and key in self.cache:
            self.hits+=1;self.cache.move_to_end(key);kind,data=self.cache[key]
            if kind=='abstain':return {'seed':seed,'verified':False,'error':data}
            p=_thaw(data);result=_summary(p,s,seed)
            if result['verified']:return result
            # Never trust stale positives: redo native search if verifier rejects.
            self.cache.pop(key);self.invalidations+=1
        self.misses+=1
        try:
            p=core.plan_task(s,seed);result=_summary(p,s,seed)
            if self.enabled and result['verified'] and len(p.approach)+len(p.transfer)<=2048:self._store(key,('plan',_freeze(p)))
            return result
        except core.PlanError as e:
            result={'seed':seed,'verified':False,'error':str(e)}
            # Only deterministic PlanError, no generic errors, no claim of impossibility.
            if self.enabled:self._store(key,('abstain',str(e)))
            return result

def run(request):
    if type(request) is not dict or set(request)!={'schema','origin','experimental','batches'} or request['schema']!='praxis.toy-summary-batch/1' or request['origin']!='synthetic-toy' or type(request['experimental']) is not bool:
        raise ValueError('Lote virtual sintético explícito exigido')
    batches=request['batches']
    if type(batches) is not list or not 1<=len(batches)<=16:raise ValueError('Até 16 lotes')
    parsed=[];n=0
    for row in batches:
        if type(row) is not dict or set(row)!={'scene','revision','seed','count'}:raise ValueError('Lote inválido')
        s=scene(row['scene'],row['revision']);seed=row['seed'];count=row['count']
        if type(seed) is not int or type(count) is not int or not 1<=count<=8 or not 0<=seed<=1000000-count+1:raise ValueError('Semente ou contagem inválida')
        n+=count;parsed.append((row,s,seed,count))
    if n>64:raise ValueError('Até 64 consultas por chamada')
    session=ToyBatch(request['experimental'])
    groups=[{'scene':row['scene'],'revision':row['revision'],'results':[session.query(s,seed+i) for i in range(count)]} for row,s,seed,count in parsed]
    return {'scope':'fixed_virtual_toy_summary_only','hardware':False,'executed_hardware':False,'promoted':False,'results':groups,'cache':{'enabled':session.enabled,'hits':session.hits,'misses':session.misses,'evictions':session.evictions,'invalidations':session.invalidations,'max_entries':session.limit,'entries':len(session.cache)}}
def json_call(payload):
    if len(payload)>20000:raise ValueError('JSON acima do limite')
    return json.dumps(run(json.loads(payload)),ensure_ascii=False,allow_nan=False)
def local_server(port=0):
    """Independent loopback API; no access to native app memory or physical endpoints."""
    from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def response(self,status,body):
            b=json.dumps(body,ensure_ascii=False,allow_nan=False).encode('utf8')
            self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8')
            self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
        def do_POST(self):
            host=f'127.0.0.1:{self.server.server_port}'
            if self.headers.get('Host')!=host or self.headers.get('Origin') not in (None,'http://'+host):
                return self.response(403,{'error':'Origem recusada'})
            if self.path!='/api/toy-summary-batch':return self.response(404,{'error':'Rota não encontrada'})
            try:
                n=int(self.headers.get('Content-Length','0'))
                if not 0<n<=20000 or self.headers.get_content_type()!='application/json':raise ValueError('JSON local limitado exigido')
                result=run(json.loads(self.rfile.read(n).decode('utf8')))
                return self.response(200,result)
            except (ValueError,TypeError,KeyError,UnicodeError) as e:return self.response(400,{'error':str(e)})
    return ThreadingHTTPServer(('127.0.0.1',port),Handler)
if __name__=='__main__':
    if sys.argv[1:]==['--serve']:
        with local_server() as h:
            print(f'PRAXIS toy HTTP http://127.0.0.1:{h.server_port}',flush=True)
            try:h.serve_forever()
            except KeyboardInterrupt:pass
        sys.exit(0)
    if sys.argv[1:]:sys.exit('Use stdin artificial ou --serve')
    try:print(json_call(sys.stdin.read(20001)))
    except (TypeError,ValueError,KeyError) as e:print(json.dumps({'error':str(e)},ensure_ascii=False),file=sys.stderr);sys.exit(2)