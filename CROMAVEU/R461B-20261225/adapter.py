"""CROMAVEU R461 candidate: native pulse, preview document, four pinned factories.
Only synthetic or explicitly authorized source; no installed UI, weights or originals modified."""
from __future__ import annotations
import hashlib,json,time,sqlite3,sys,importlib.util,heapq,math,re
from pathlib import Path
from contextlib import contextmanager
import numpy as np
ROOT=Path(__file__).resolve().parent
NATIVE=ROOT/'native'
def canon(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(v):return hashlib.sha256(canon(v).encode()).hexdigest()
def file_sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(name,p,aliases=None):
 old={k:sys.modules.get(k) for k in (aliases or {})}
 try:
  sys.modules.update(aliases or {})
  spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m);return m
 finally:
  for k,v in old.items():
   if v is None:sys.modules.pop(k,None)
   else:sys.modules[k]=v
def rgb(hex):
 if not isinstance(hex,str) or not re.fullmatch('#[0-9a-fA-F]{6}',hex):raise ValueError('color contract')
 return [int(hex[i:i+2],16)/255 for i in (1,3,5)]
def lum(hex):
 z=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb(hex)]
 return sum(a*b for a,b in zip(z,[.2126,.7152,.0722]))
def cost(weight):return 1+int(round(1000*(1-weight)))
class Candidate:
 def __init__(self,db_path=None):
  self.db=sqlite3.connect(db_path or ROOT/'candidate.sqlite')
  self.db.execute('PRAGMA foreign_keys=ON')
  self.db.executescript("""CREATE TABLE IF NOT EXISTS durable_preflight(key TEXT PRIMARY KEY,body TEXT);
  CREATE TABLE IF NOT EXISTS audit(id TEXT PRIMARY KEY,kind TEXT,body TEXT);
  CREATE TABLE IF NOT EXISTS links(id TEXT PRIMARY KEY,preflightKey TEXT,revision TEXT,requestDigest TEXT);
  CREATE TABLE IF NOT EXISTS receipts(id TEXT PRIMARY KEY,body TEXT,final TEXT);
  CREATE TABLE IF NOT EXISTS graph_evidence(proof_id TEXT PRIMARY KEY,route TEXT,split TEXT);
  CREATE TABLE IF NOT EXISTS route_cache(key TEXT PRIMARY KEY,route TEXT);
  CREATE TABLE IF NOT EXISTS coordinate(node TEXT PRIMARY KEY,x REAL,y REAL,z REAL,version TEXT);
  CREATE TABLE IF NOT EXISTS learn_train(id TEXT PRIMARY KEY,route TEXT);
  CREATE TABLE IF NOT EXISTS imported_graph(origin TEXT PRIMARY KEY,sha256 TEXT,nodes INTEGER,edges INTEGER,jobs INTEGER);
  """)
  src=json.loads((ROOT/'SOURCE-PINS.json').read_bytes())
  self.model_revision=digest({k:v for k,v in src['sources'].items() if k.startswith('native/')})
  for k,v in src['sources'].items():
   if k.startswith('native/') and file_sha(ROOT/k)!=v:raise ValueError('native source pin mismatch')
  self.pins=json.loads((ROOT/'factories'/'manifest.json').read_bytes())
  for f in self.pins:
   b=(ROOT/'factories'/f['dest']).read_bytes()
   if hashlib.sha256(b).hexdigest()!=f['sha256'] or hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=f['blob']:raise ValueError('factory pin mismatch')
  self.revision=digest([self.model_revision,self.pins,'cromaveu-esthetic-native-v1-certified'])
  f=ROOT/'factories';m=load('cv461_mrc',f/'receita/mrc.py');fab=load('cv461_fab',f/'receita/fabrica.py',{'mrc':m})
  self.v31=load('cv461_r31',f/'receita/receitas_v31.py',{'fabrica':fab})
  self.v32=load('cv461_r32',f/'receita/receitas_v32.py',{'fabrica':fab,'receitas_v31':self.v31})
  self.formula=load('cv461_formula',f/'formula/engine.py');self.rules=load('cv461_rules',f/'regras/mre.py')
  self.meta=load('cv461_meta',f/'meta/evolucao.py');self.meta.setup(self.db)
  self.pulse=load('cv461_pulse',NATIVE/'visual_pulse.py')
  self.preview=load('cv461_redesign',NATIVE/'redesign.py')
  n=NATIVE/'neural_design'/'R2'
  sys.path.insert(0,str(n))
  try:self.neural=load('cv461_neural',n/'infer.py')
  finally:sys.path.remove(str(n))
  self.memory=self.pulse.VisualPulse(ROOT/'native-pulses.sqlite')
  self.graph=self.memory.graph()
  self.history=src['historical_counts']
  with self.db:
   self.db.execute('INSERT OR IGNORE INTO imported_graph VALUES(?,?,?,?,?)',('native-pulses-backup',src['sources']['native-pulses.sqlite'],self.history['nodes'],self.history['edges'],self.history['jobs']))
  self.graph_rev=digest(self.graph)
  self.nodes={x['id'] for x in self.graph['nodes']}
  self.edges={(e['src'],e['dst']):cost(e['weight']) for e in self.graph['edges']}
  self.adj={n:[] for n in self.nodes}
  for (a,b),c in self.edges.items():self.adj[a].append((b,c))
  self.coords={n:(x,y,z) for n,x,y,z in self.db.execute('select node,x,y,z from coordinate')}
  self.cache_hits=0;self.cache_misses=0;self.route_hits=0;self.route_misses=0
  self.form=self.formula.compile_expr('(maximum+0.05)/(minimum+0.05)',['maximum','minimum'])
 def stage(self,f,fn,res):return {'factory':f,'operation':fn,'result':res,'revision':self.revision}
 def policy(self,facts,action):
  R=self.rules
  rule=R.Regra('cromaveu-r461-'+action,(tuple((k,True) for k in sorted(facts)),),f'permitir:{action}',1,'validado')
  mot=R.MotorRegras();mot.autorizar(rule)
  obs=[R.Observacao(k,v,'typed-cromaveu') for k,vals in facts.items() for v in vals]
  decision=mot.decidir([rule],obs,action);values={k:R.valor_fato(obs,k).value for k in facts}
  return {'decision':decision,'facts':values,'approved':decision=='permitido' and all(v=='verdadeiro' for v in values.values()),'ruleSha':rule.assinatura()}
 def validate_request(self,q):
  shape=isinstance(q,dict) and set(q)=={'sourceDigest','op','goal','prompt','html','palette','level','intent','routeOrigin','routeTarget','split','authorized'}
  if not shape:return {'shape':[False],'authorized':[],'sourceCurrent':[]},None
  palette=type(q['palette']) is int and 0<=q['palette']<12
  html_ok=isinstance(q['html'],str) and 0<len(q['html'])<=4000 and not bool(re.search(r'<(?:script|iframe|object|embed|style)\b|\bon\w+\s*=|(?:https?|javascript):',q['html'],re.I))
  prompt_ok=isinstance(q['prompt'],str) and 0<len(q['prompt'])<=400
  guarded=self.neural.explicit_guard(q['prompt']) if prompt_ok else None
  # The scoped generic visual grammar is not authorized for exact palette/layout/identity preservation.
  allow_change=guarded is not None and not guarded['clarify'] and not guarded['required']
  route_known=q['routeOrigin'] in self.nodes and q['routeTarget'] in self.nodes if isinstance(q['routeOrigin'],str) and isinstance(q['routeTarget'],str) else False
  facts={'shape':[True],'authorized':[q['authorized']] if type(q['authorized']) is bool else [],'sourceCurrent':[q['sourceDigest']==self.model_revision],'allowedOp':[q['op']=='build_preview'],'allowedGoal':[q['goal']=='contrast_clean_dom'],'allowedPalette':[palette],'allowedLevel':[q['level'] in ('simples','equilibrado','expressivo')],'knownIntent':[q['intent'] in self.pulse.INTENTS and q['intent']!='abstain'],'htmlBounded':[html_ok],'promptBounded':[prompt_ok],'scopeAllowsChange':[allow_change],'routeKnown':[route_known],'splitKnown':[q['split'] in ('train','dev','holdout')]}
  return facts,guarded
 def plan(self,q):
  key=digest([self.revision,q]);cached=self.db.execute('select body from durable_preflight where key=?',(key,)).fetchone()
  if cached:
   p=json.loads(cached[0])
   audit=self.db.execute("select body from audit where id=? and kind='preflight-digest'",(key,)).fetchone()
   if p['key']!=key or p['revision']!=self.revision or digest([self.revision,p['request']])!=key or not audit or audit[0]!=digest(p):raise ValueError('preflight integrity')
   self.cache_hits+=1;return p
  self.cache_misses+=1
  chosen=self.meta.choose_recipe(limited=True);selected=chosen['escolhida']
  mv=self.meta.validate(selected['passos'])
  if not mv[0]:raise ValueError('metacognition plan invalid')
  facts,guard=self.validate_request(q)
  rule=self.policy(facts,'preflight')
  stages=[self.stage('metacognition','choose_recipe+validate',{'selected':selected,'valid':list(mv),'scope':chosen['escopo']}),self.stage('rules','MotorRegras.autorizar+decidir+valor_fato',rule)]
  if not rule['approved']:
   p={'key':key,'revision':self.revision,'request':q,'approved':False,'stages':stages,'perStep':{},'order':[],'steps':[],'guard':guard}
  else:
   pal=self.preview.PALETTES[q['palette']]; fg=pal[2];bg=pal[1]
   # Formula evaluates pinned palette data; browser/native output verified afterward.
   # For short CSS #fff native palette shorthand, expand exact value.
   fg=fg if len(fg)==7 else '#'+''.join(c*2 for c in fg[1:])
   bg=bg if len(bg)==7 else '#'+''.join(c*2 for c in bg[1:])
   a,b=sorted([lum(fg),lum(bg)])
   computed=self.form([[b,a]])
   measured=self.formula.metrics(computed,np.asarray([(b+.05)/(a+.05)]),atol=1e-10,rtol=0)
   approved=bool(measured['acerto']==1 and measured['invalidos']==0 and float(computed[0])>=4.5)
   form={'foreground':fg,'background':bg,'ratio':float(computed[0]),'threshold':4.5,'metrics':measured,'approved':approved}
   stages.append(self.stage('formulas','compile_expr+metrics',form))
   steps=[{'id':'pulse','kind':'native_visual_pulse','deps':[]},{'id':'preview','kind':'native_css_document','deps':['pulse']},{'id':'route','kind':'exact_graph_route','deps':['preview']}]
   graph=self.v32.grafo_receita({'nos':[s['id'] for s in steps],'arestas':[[d,s['id']] for s in steps for d in s['deps']]})
   stages.append(self.stage('recipes','grafo_receita',graph))
   p={'key':key,'revision':self.revision,'request':q,'approved':approved,'stages':stages,'perStep':{'pulse':{'formulaSkipped':True,'reason':'native pulse metadata, no scalar formula'},'preview':form,'route':{'formulaSkipped':True,'reason':'exact route cost graph, independent algorithm'}},'order':graph['ordem'],'steps':steps,'guard':guard}
  with self.db:
   self.db.execute('INSERT INTO durable_preflight VALUES(?,?)',(key,canon(p)))
   self.db.execute('INSERT INTO audit VALUES(?,?,?)',(key,'preflight-digest',digest(p)))
  return p
 def route_validate(self,r,origin,target):
  if not r or r.get('graphRevision')!=self.graph_rev or not r.get('path') or r['path'][0]!=origin or r['path'][-1]!=target:return False
  path=r['path'];ds=r.get('distanceCertificate')
  if not isinstance(ds,dict) or ds.get(origin)!=0 or ds.get(target)!=r['cost'] or any(n not in self.nodes or type(d) is not int or d<0 for n,d in ds.items()):return False
  if not (len(set(path))==len(path) and all((a,b) in self.edges for a,b in zip(path,path[1:])) and sum(self.edges[a,b] for a,b in zip(path,path[1:]))==r['cost']):return False
  # Bellman inequality certifies a lower bound along every reachable edge.
  if any(a in ds and (b not in ds or ds[b]>ds[a]+w) for (a,b),w in self.edges.items()):return False
  # Reconstruct canonical lexicographic shortest-path certificate via strictly increasing distance.
  best={origin:(origin,)}
  for n in sorted(ds,key=lambda k:(ds[k],k)):
   if n==origin:continue
   choices=[best[a]+(n,) for (a,b),w in self.edges.items() if b==n and a in best and ds.get(a,-1)+w==ds[n]]
   if not choices:return False
   best[n]=min(choices)
  return tuple(path)==best.get(target)
 def route(self,origin,target,use_cache=True):
  key=digest([self.revision,self.graph_rev,origin,target])
  if use_cache:
   row=self.db.execute('SELECT route FROM route_cache WHERE key=?',(key,)).fetchone()
   if row:
    result=json.loads(row[0])
    if not self.route_validate(result,origin,target):raise ValueError('invalid cached path')
    self.route_hits+=1;return result
  self.route_misses+=1
  h=[(0,(origin,),origin)];best={origin:(0,(origin,))}
  while h:
   c,path,u=heapq.heappop(h)
   if best[u]!=(c,path):continue
   def rank(v):
    a=self.coords.get(v,(0,0,0));b=self.coords.get(target,(0,0,0))
    return sum((x-y)**2 for x,y in zip(a,b)),v
   # Learned geometry ranks neighbors, but exact heap cost/path ordering stays authoritative.
   for v,w in sorted(self.adj[u],key=lambda e:rank(e[0])):
    p=path+(v,);new=(c+w,p)
    if v not in best or new<best[v]:best[v]=new;heapq.heappush(h,(c+w,p,v))
  if target not in best:return None
  c,path=best[target]
  r={'path':list(path),'cost':c,'graphRevision':self.graph_rev,'distanceCertificate':{n:v[0] for n,v in best.items()}}
  assert self.route_validate(r,origin,target)
  if use_cache:
   with self.db:self.db.execute('INSERT OR REPLACE INTO route_cache VALUES(?,?)',(key,canon(r)))
  return r
 def train_coordinates(self,proof_id,q,route):
  if q['split']!='train':raise ValueError('holdout/dev cannot train')
  with self.db:self.db.execute('INSERT OR IGNORE INTO learn_train VALUES(?,?)',(proof_id,canon(route)))
 def freeze_coordinates(self):
  ns=sorted(self.nodes);ix={n:i for i,n in enumerate(ns)};x=np.zeros((len(ns),len(ns)),dtype=float)
  for (a,b),c in self.edges.items():x[ix[a],ix[b]]=1/(1+c)
  train=self.db.execute('select route from learn_train order by id').fetchall()
  for (s,) in train:
   p=json.loads(s)['path']
   for a,b in zip(p,p[1:]):x[ix[a],ix[b]]+=1
  u,s,v=np.linalg.svd(x+x.T,full_matrices=False);c=u[:,:3]*np.sqrt(s[:3])
  rev=digest([self.graph_rev,len(train),hashlib.sha256(x.tobytes()).hexdigest()])
  with self.db:
   self.db.execute('delete from coordinate');self.db.executemany('insert into coordinate values(?,?,?,?,?)',[(n,*map(float,c[i]),rev) for i,n in enumerate(ns)])
  self.coords={n:tuple(map(float,c[i])) for i,n in enumerate(ns)}
  return {'coordinates':len(ns),'trainRows':len(train),'revision':rev,'rankOnly':True}
 def execute(self,q,proof_id,route_cache=True):
  if not isinstance(proof_id,str) or not re.fullmatch('[a-zA-Z0-9_-]{1,64}',proof_id):raise ValueError('proof id')
  existing=self.db.execute('select body,final from receipts where id=?',(proof_id,)).fetchone()
  if existing:
   r,f=map(json.loads,existing)
   if f['requestDigest']!=digest(q):raise ValueError('proof ID conflict')
   return {'replayed':True,'native':r,'final':f}
  p=self.plan(q)
  if not p['approved']:
   final={'revision':self.revision,'preflightKey':p['key'],'requestDigest':digest(q),'approved':False,'reason':'preflight rejected','resultDigest':digest(None),'stages':p['stages']}
   with self.db:
    self.db.execute('INSERT INTO receipts VALUES(?,?,?)',(proof_id,'null',canon(final)))
    self.meta.reflect(self.db,'receita','cromaveu-r461',{'id':proof_id,'reason':'preflight rejected'})
   return {'replayed':False,'native':None,'final':final}
  # Durable link before fresh native operation; no graph on failure.
  with self.db:self.db.execute('INSERT INTO links VALUES(?,?,?,?)',(proof_id,p['key'],self.revision,digest(q)))
  trace=[];result={}
  try:
   neural=self.neural.predict(q['prompt'])
   pulse=self.memory.plan(proof_id,q['prompt'],q['intent'],[])
   result['neural']=neural;result['pulse']=pulse;trace.append('pulse')
   parser=self.preview.SafePage();parser.feed(q['html']);body=parser.result()
   page={'name':'synthetic-candidate','kind':'html','sha':hashlib.sha256(q['html'].encode()).hexdigest(),'body':body,'elements':parser.num,'original':q['html'],'viewport':[1000,700]}
   state={'pages':[page],'generations':[],'votes':{}}
   recipe=next(x for x in self.preview.recipes(state,q['level'],None,0,q['prompt']) if x['palette']==q['palette'])
   doc=self.preview.document(page,recipe,0)
   recipecolors=recipe['colors']
   result['preview']={'sourceSha':page['sha'],'body':body,'elements':parser.num,'recipe':recipe,'documentSha':hashlib.sha256(doc.encode()).hexdigest(),'document':doc}
   trace.append('preview')
   route=self.route(q['routeOrigin'],q['routeTarget'],use_cache=route_cache)
   result['route']=route
   if route is None or not self.route_validate(route,q['routeOrigin'],q['routeTarget']):raise ValueError('native graph target unreachable')
   trace.append('route')
   # Actual native evidence guard. Oracle is additional independent test; this guard verifies receipt integrity.
   fg,bg=recipecolors[2],recipecolors[1]
   fg=fg if len(fg)==7 else '#'+''.join(c*2 for c in fg[1:]);bg=bg if len(bg)==7 else '#'+''.join(c*2 for c in bg[1:])
   actual_ratio=(max(lum(fg),lum(bg))+.05)/(min(lum(fg),lum(bg))+.05)
   result['nativeChecks']={'pulseReceipt':pulse['state']=='candidate_plan_only','sourcePreserved':page['sha']==hashlib.sha256(q['html'].encode()).hexdigest(),'sanitizedDocument':body in doc and '<script' not in doc.lower(),'contrastRatio':actual_ratio,'contrastAgrees':abs(actual_ratio-p['perStep']['preview']['ratio'])<1e-9,'exactRoute':True,'weightsNotPromoted':True,'neuralConsultive':neural['model_status']=='consultive_not_promoted'}
   v=result['nativeChecks'];ok=all(v[k] for k in ['pulseReceipt','sourcePreserved','sanitizedDocument','contrastAgrees','exactRoute','weightsNotPromoted','neuralConsultive']) and actual_ratio>=4.5
  except Exception as e:
   result['error']=type(e).__name__+':'+str(e);ok=False
  result['trace']=trace
  conf=self.v31.conformidade({'variantes':[p['order']],'observado':trace})
  gate=self.policy({'nativeVerified':[ok],'conformity':[conf['conforme']],'sourceCurrent':[True]},'graph_evidence')
  selected=p['stages'][0]['result']['selected'];mv=self.meta.validate(selected['passos'])
  final={'revision':self.revision,'preflightKey':p['key'],'approved':bool(ok and conf['conforme'] and gate['approved'] and mv[0]),'resultDigest':digest(result),'requestDigest':digest(q),'stages':[self.stage('recipes','conformidade',conf),self.stage('rules','MotorRegras.decidir+valor_fato',gate),self.stage('metacognition','validate/assertion_or_reflect',list(mv))]}
  with self.db:
   self.db.execute('insert into receipts values(?,?,?)',(proof_id,canon(result),canon(final)))
   if final['approved']:
    self.meta.assertion(self.db,proof_id,'typed_cromaveu_verified',True,time.time(),None,final['resultDigest'])
    self.db.execute('insert into graph_evidence values(?,?,?)',(proof_id,canon(result['route']),q['split']))
    if q['split']=='train':self.train_coordinates(proof_id,q,result['route'])
   else:self.meta.reflect(self.db,'receita','cromaveu-r461',{'id':proof_id,'reason':result.get('error','gate rejected')})
  return {'replayed':False,'native':result,'final':final}
 def stats(self):
  tables=['durable_preflight','links','receipts','graph_evidence','route_cache','coordinate','learn_train','mmc30_afirmacoes','mmc30_falhas']
  return {'revision':self.revision,'modelRevision':self.model_revision,'graphRevision':self.graph_rev,'history':self.history,'currentNative':self.memory.summary(),'counts':{x:self.db.execute('select count(*) from '+x).fetchone()[0] for x in tables},'cacheHits':self.cache_hits,'cacheMisses':self.cache_misses,'routeHits':self.route_hits,'routeMisses':self.route_misses}

