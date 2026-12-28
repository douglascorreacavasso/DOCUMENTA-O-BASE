"""CROMAVEU candidate CPU-only design routing/audit. No model weights or rendering claim."""
from __future__ import annotations
import argparse,json,hashlib,sqlite3,math,re,time,unicodedata
from pathlib import Path
from contextlib import closing

SCHEMA='cromaveu.visual-pulse/1'
INTENTS={'redesign','adjust','compare','annotate','diagnose','learn','abstain'}
LABELS={'preserve_palette','preserve_identity','preserve_layout','contrast','hierarchy','objective_ux','dark','glass','illustrated','anime','cyberpunk','futuristic','professional','minimal','contradiction','abstain'}
HARD={'preserve_palette','preserve_identity','preserve_layout','contrast','objective_ux'}
# ID, mesa, nivel, intent match, constraint match, rule, recipe. Only bounded design-domain semantics.
PULSES=[
 ('palette_lock','Identidade e paleta',4,('redesign','adjust'),('preserve_palette',),'Não alterar cores explicitamente bloqueadas.','Inventariar e fixar tokens; aferir contraste; se conflito, pedir decisão.'),
 ('identity_lock','Identidade e paleta',5,('redesign','adjust'),('preserve_identity',),'Nome, logo e assinatura preservados.','Fixar identidade original antes de variantes.'),
 ('layout_lock','Estrutura e conteúdo',5,('redesign','adjust'),('preserve_layout',),'Não substituir estrutura quando bloqueada.','Mapear DOM e regiões; variar apenas atributos permitidos.'),
 ('content_guard','Estrutura e conteúdo',6,('redesign','diagnose'),('preserve_layout','preserve_identity'),'Não confundir OCR degradado com a estrutura original.','Preferir DOM real; separar original e proposta; abster se ausente.'),
 ('contrast_guard','Acessibilidade',5,('adjust','diagnose'),('contrast',),'Legibilidade antes de decoração.','Calcular contraste efetivo; bloquear regressão de legibilidade.'),
 ('accessible_controls','Acessibilidade',6,('adjust','diagnose'),('objective_ux','contrast'),'Controles operáveis por mouse e teclado.','Testar foco, nomes e alvos; preservar navegação.'),
 ('hierarchy_map','Hierarquia visual',5,('redesign','adjust'),('hierarchy',),'Hierarquia acompanha tarefa principal.','Agrupar controles, ordenar navegação e títulos.'),
 ('purpose_layout','Hierarquia visual',7,('redesign','diagnose'),('objective_ux','hierarchy'),'Canvas e tarefa central dominam a área.','Medir regiões relevantes e retirar painéis dispensáveis.'),
 ('adaptive_grid','Responsivo',6,('adjust','redesign'),('preserve_layout','objective_ux'),'Adaptar sem ocultar a função.','Verificar grade em duas resoluções.'),
 ('responsive_gates','Responsivo',7,('diagnose','compare'),('objective_ux','preserve_layout'),'Sem recorte sem rolagem.','Verificar limites, scroll e alvos em viewport mínimo.'),
 ('material_glass','Estilos e materiais',4,('redesign','adjust'),('glass',),'Vidro não pode sacrificar leitura.','Separar superfície de texto e verificar fundo.'),
 ('style_palette','Estilos e materiais',5,('redesign','adjust'),('dark','professional','minimal'),'Estilo não supera restrições.','Aplicar tokens somente em elementos modificáveis.'),
 ('illustration_style','Estilos criativos',5,('redesign','adjust'),('illustrated','anime'),'Ilustrações preservam autoria e função.','Propor ilustração separada, não copiar referência.'),
 ('future_style','Estilos criativos',6,('redesign','adjust'),('cyberpunk','futuristic'),'Efeitos não eliminam affordances.','Manter estados claros e contraste; evitar ruído visual.'),
 ('comparison_pair','Comparação',6,('compare','redesign'),('preserve_layout','preserve_identity'),'Original imutável e proposta simultâneos.','Apresentar antes/depois, regiões pareadas e divergências.'),
 ('comparison_measure','Comparação',8,('compare','diagnose'),('contrast','hierarchy','objective_ux'),'Comparação quantitativa separada do julgamento estético.','Registrar viewport, área útil, contraste, diferenças verificadas.'),
 ('annotation_capture','Curadoria e feedback',5,('annotate','learn'),('hierarchy','objective_ux'),'Feedback é evidência, não verdade automática.','Salvar região, comentário, versão e origem.'),
 ('feedback_gate','Curadoria e feedback',8,('learn','annotate'),('contradiction','abstain'),'Peso só muda após contra-prova e revisão explícita.','Guardar candidato em quarentena; avaliar prova antes/depois.'),
 ('error_repro','Diagnóstico',6,('diagnose','adjust'),('contrast','objective_ux'),'Erro visual demanda reprodução.','Localizar regra violada; construir caso mínimo testável.'),
 ('regression_gate','Diagnóstico',8,('diagnose','compare'),('preserve_palette','preserve_identity','preserve_layout'),'Não promover variante com regressão de regra.','Comparar invariantes e registrar resultado independente.'),
 ('evidence_graph','Grafo e memória',7,('learn','compare'),('preserve_identity','preserve_layout'),'Proveniência rastreável.','Ligar pedido, regra, receita, decisão e evidência com digest.'),
 ('bounded_weights','Grafo e memória',8,('learn',),('objective_ux','contrast'),'Pesos de seleção limitados e reversíveis; não são tensores.','Auditar peso antigo, novo e evidência; não deletar aresta.'),
 ('conflict_hold','Meta-revisão',9,('abstain','diagnose'),('contradiction','abstain'),'Conflito não se resolve por palpite.','Abster, listar restrições e solicitar decisão.'),
 ('promotion_gate','Meta-revisão',9,('learn','redesign'),('preserve_palette','preserve_identity','preserve_layout'),'Candidato não é promoção.','Exigir validação independente e autorização de promoção.')]
BY_ID={p[0]:p for p in PULSES}

def canon(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(v):return hashlib.sha256(canon(v).encode()).hexdigest()
def normal(s):return ''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))
def validid(s):return isinstance(s,str) and bool(re.fullmatch(r'[A-Za-z0-9_-]{1,64}',s))
class Refused(ValueError):pass

def explicit_constraints(prompt):
 s=normal(prompt); out=set()
 prefixes=r'(?:manter|mantenha|preservar|preserve|conservar|conserve|nao alter[ae]|nao mud[ae]|sem mud[ae]r)\s+(?:as?\s+|os?\s+)?'
 for name,pat in [('preserve_palette',r'(?:palh?eta(?: de cores)?|cores|cor|tons|coloracao)'),('preserve_identity',r'(?:identidade|marca|logo|logotipo|nome|icone)'),('preserve_layout',r'(?:layout|estrutura|composicao|disposicao|posicionamento)')]:
  if re.search(prefixes+pat,s):out.add(name)
 if re.search(r'palh?eta\s+(?:original|de cores original)|cores\s+originais',s):out.add('preserve_palette')
 if re.search(r'contraste|legibilidade|acessibilidade',s):out.add('contrast')
 if re.search(r'ergonomia|fluxo|area util|objetivo da tela|usabilidade',s):out.add('objective_ux')
 if 'preserve_palette' in out and re.search(r'(?:alterar|mudar|trocar|substituir)\s+(?:todas?\s+)?(?:as\s+)?(?:cores|palh?eta)',s):out.add('contradiction')
 return out

class VisualPulse:
 def __init__(self,path,allow_fixture=False):
  self.allow_fixture=allow_fixture is True;self.path=Path(path);self.path.parent.mkdir(parents=True,exist_ok=True);self._seed()
 def db(self):
  c=sqlite3.connect(self.path,timeout=12);c.row_factory=sqlite3.Row;c.execute('PRAGMA foreign_keys=ON');return c
 def _seed(self):
  with closing(self.db()) as d,d:
   d.executescript('''CREATE TABLE IF NOT EXISTS nodes(id TEXT PRIMARY KEY,kind TEXT NOT NULL,label TEXT NOT NULL);
   CREATE TABLE IF NOT EXISTS edges(src TEXT NOT NULL REFERENCES nodes(id),dst TEXT NOT NULL REFERENCES nodes(id),kind TEXT NOT NULL,weight REAL NOT NULL CHECK(weight>=0.1 AND weight<=1),hard INTEGER DEFAULT 0,successes INTEGER DEFAULT 0,failures INTEGER DEFAULT 0,PRIMARY KEY(src,dst,kind));
   CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY,input_sha TEXT NOT NULL,receipt TEXT NOT NULL);
   CREATE TABLE IF NOT EXISTS feedback(id TEXT PRIMARY KEY,request TEXT REFERENCES jobs(id),payload_sha TEXT NOT NULL,payload TEXT NOT NULL,status TEXT NOT NULL,report TEXT);
   CREATE TABLE IF NOT EXISTS changes(id INTEGER PRIMARY KEY AUTOINCREMENT,event TEXT,src TEXT,dst TEXT,kind TEXT,old REAL,new REAL,evidence TEXT,UNIQUE(event,src,dst,kind));''')
   def node(i,k,t):d.execute('INSERT OR IGNORE INTO nodes VALUES(?,?,?)',(i,k,t))
   def edge(a,b,k,w=.6,h=0):d.execute('INSERT OR IGNORE INTO edges(src,dst,kind,weight,hard) VALUES(?,?,?,?,?)',(a,b,k,w,h))
   for i in INTENTS:node('intent:'+i,'intencao',i)
   for i in LABELS:node('constraint:'+i,'restricao',i)
   for i,desk,level,intents,labels,rule,recipe in PULSES:
    pi='pulse:'+i;di='desk:'+desk;ri='rule:'+i;ci='recipe:'+i
    node(pi,'pulso',i);node(di,'mesa',desk);node(ri,'regra',rule);node(ci,'receita',recipe)
    for intent in intents:edge('intent:'+intent,pi,'roteia',.55)
    for label in labels:edge('constraint:'+label,pi,'protege' if label in HARD else 'roteia',.95 if label in HARD else .75,int(label in HARD))
    edge(pi,di,'mesa',.6);edge(pi,ri,'consulta',1,1);edge(ri,ci,'orienta',1,1)
 def plan(self,request_id,prompt,intent,constraints=()):
  if not validid(request_id) or not isinstance(prompt,str) or not 1<=len(prompt)<=10000 or intent not in INTENTS or isinstance(constraints,str) or not isinstance(constraints,(list,tuple,set)) or not set(constraints)<=LABELS:raise Refused('invalid request')
  labels=set(constraints)|explicit_constraints(prompt);input_sha=digest({'prompt':prompt,'intent':intent,'constraints':sorted(labels)})
  with closing(self.db()) as d,d:
   d.execute('BEGIN IMMEDIATE');old=d.execute('SELECT * FROM jobs WHERE id=?',(request_id,)).fetchone()
   if old:
    if old['input_sha']!=input_sha:raise Refused('request ID conflict')
    return {'replayed':True,**json.loads(old['receipt'])}
   sources={'intent:'+intent:1.0,**{'constraint:'+x:1.0 for x in labels}}
   # Bounded propagation: at most top-five outgoing edges/source, 3 hops, energy damping .5.
   # Hard constraints separately survive score truncation; no hard rule depends on graph ranking.
   activation=dict(sources);front=sources;trace=[]
   for depth in range(1,4):
    nxt={}
    for src,val in sorted(front.items()):
     for edge in d.execute('SELECT dst,kind,weight FROM edges WHERE src=? ORDER BY hard DESC,weight DESC,dst LIMIT 5',(src,)):
      energy=round(val*.5*edge['weight'],8);dst=edge['dst'];nxt[dst]=max(energy,nxt.get(dst,0));activation[dst]=max(activation.get(dst,0),energy);trace.append({'hop':depth,'src':src,'dst':dst,'type':edge['kind'],'weight':edge['weight'],'energy':energy})
    front=nxt
   required={x[0] for x in PULSES if set(x[4])&labels&HARD}
   selected={k[6:] for k,v in activation.items() if k.startswith('pulse:') and v>=.2}|required
   abstain=intent=='abstain' or bool(labels&{'contradiction','abstain'})
   if abstain:selected={'conflict_hold'}|required
   pulses=[{'id':i,'mesa':BY_ID[i][1],'nivel':BY_ID[i][2],'activation':activation.get('pulse:'+i,0),'mandatory':i in required,'rule':BY_ID[i][5],'recipe':BY_ID[i][6]} for i in sorted(selected,key=lambda x:(x not in required,-activation.get('pulse:'+x,0),x))]
   receipt={'schema':SCHEMA,'request_id':request_id,'input_sha':input_sha,'intent':intent,'constraints':sorted(labels),'hard_constraints':sorted(labels&HARD),'state':'abstain_conflict' if abstain else 'candidate_plan_only','pulses':pulses,'trace':trace,'scope':'routing metadata only; no DOM/render/neural inference; hard rules independent of score','promoted':False,'model_calls':0,'weights_changed':False}
   receipt['receipt_sha']=digest(receipt);d.execute('INSERT INTO jobs VALUES(?,?,?)',(request_id,input_sha,canon(receipt)));return {'replayed':False,**receipt}
 def feedback(self,event_id,request_id,receipt_sha,edge,verdict,evidence_sha):
  if not validid(event_id) or verdict not in ('pass','fail') or not isinstance(edge,(list,tuple)) or len(edge)!=3 or not all(isinstance(x,str) for x in edge) or not isinstance(evidence_sha,str) or not re.fullmatch('[0-9a-f]{64}',evidence_sha):raise Refused('invalid feedback')
  payload={'receipt_sha':receipt_sha,'edge':list(edge),'verdict':verdict,'evidence_sha':evidence_sha};ph=digest(payload)
  with closing(self.db()) as d,d:
   d.execute('BEGIN IMMEDIATE');old=d.execute('SELECT * FROM feedback WHERE id=?',(event_id,)).fetchone()
   if old:
    if old['payload_sha']!=ph or old['request']!=request_id:raise Refused('feedback ID conflict')
    return {'replayed':True,'status':old['status'],'weights_changed':False}
   j=d.execute('SELECT receipt FROM jobs WHERE id=?',(request_id,)).fetchone();r=json.loads(j[0]) if j else None
   if not r or r['receipt_sha']!=receipt_sha or r['state']!='candidate_plan_only':raise Refused('invalid or abstained receipt')
   if not any([t['src'],t['dst'],t['type']]==list(edge) for t in r['trace']):raise Refused('edge not used in receipt')
   e=d.execute('SELECT hard FROM edges WHERE src=? AND dst=? AND kind=?',tuple(edge)).fetchone()
   if not e or e['hard']:raise Refused('hard edges immutable')
   d.execute('INSERT INTO feedback VALUES(?,?,?,?,?,NULL)',(event_id,request_id,ph,canon(payload),'quarantine'));return {'replayed':False,'status':'quarantine','weights_changed':False}
 def review(self,event_id,verification,confirmed=False):
  # Verification proof shape deliberately separated from user submission; does not authenticate verifier identity.
  if confirmed is not True or not isinstance(verification,dict) or set(verification)!={'evidence_sha','independent','origin','gate','verified'} or verification['verified'] is not True or verification['independent'] is not True or (verification['origin']!='real_verified' and not (self.allow_fixture and verification['origin']=='synthetic_fixture')) or verification['gate'] not in ('passed','failed'):raise Refused('explicit independent real evidence required')
  with closing(self.db()) as d,d:
   d.execute('BEGIN IMMEDIATE');f=d.execute('SELECT * FROM feedback WHERE id=?',(event_id,)).fetchone()
   if not f:raise Refused('unknown event')
   if f['status']!='quarantine':return {'replayed':True,'status':f['status'],'weights_changed':False}
   x=json.loads(f['payload']);expected='passed' if x['verdict']=='pass' else 'failed'
   if verification['evidence_sha']!=x['evidence_sha'] or verification['gate']!=expected:raise Refused('proof conflict')
   e=d.execute('SELECT weight,hard FROM edges WHERE src=? AND dst=? AND kind=?',tuple(x['edge'])).fetchone()
   if not e or e['hard']:raise Refused('immutable edge')
   old=e['weight'];new=round(min(1,max(.1,old+.05 if x['verdict']=='pass' else old*.92)),8)
   d.execute('UPDATE edges SET weight=?,successes=successes+?,failures=failures+? WHERE src=? AND dst=? AND kind=?',(new,int(x['verdict']=='pass'),int(x['verdict']=='fail'),*x['edge']))
   d.execute('INSERT INTO changes(event,src,dst,kind,old,new,evidence) VALUES(?,?,?,?,?,?,?)',(event_id,*x['edge'],old,new,x['evidence_sha']));d.execute('UPDATE feedback SET status=?,report=? WHERE id=?',('reviewed_local',canon(verification),event_id));return {'status':'reviewed_local','weights_changed':new!=old,'before':old,'after':new,'replayed':False,'promoted':False}
 def graph(self):
  with closing(self.db()) as d:
   return {'nodes':[dict(x) for x in d.execute('SELECT * FROM nodes ORDER BY id')],'edges':[dict(x) for x in d.execute('SELECT * FROM edges ORDER BY src,dst,kind')]}
 def summary(self):
  with closing(self.db()) as d:
   return {**{t:d.execute('SELECT COUNT(*) FROM '+t).fetchone()[0] for t in ('nodes','edges','jobs','feedback','changes')},'pulses':len(PULSES),'desks':len({x[1] for x in PULSES}),'levels':sorted({x[2] for x in PULSES}),'weights':'bounded route relevance, not neural tensor weights','training':'not performed','scope':'isolated candidate','quarantined':d.execute("SELECT COUNT(*) FROM feedback WHERE status='quarantine'").fetchone()[0]}
 def desks(self):return [{'mesa':desk,'pulses':[{'id':x[0],'nivel':x[2],'rule':x[5],'recipe':x[6]} for x in PULSES if x[1]==desk]} for desk in dict.fromkeys(x[1] for x in PULSES)]

def main():
 p=argparse.ArgumentParser();p.add_argument('--db',required=True);p.add_argument('action',choices=['summary','graph','desks','plan']);p.add_argument('--id');p.add_argument('--prompt');p.add_argument('--intent',default='redesign');p.add_argument('--constraints',nargs='*',default=[]);a=p.parse_args();m=VisualPulse(a.db);v=m.plan(a.id,a.prompt,a.intent,a.constraints) if a.action=='plan' else getattr(m,a.action)();print(canon(v))
if __name__=='__main__':main()