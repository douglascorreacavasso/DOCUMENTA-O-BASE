from pathlib import Path
import hashlib,json,sqlite3,sys
BASE=Path(__file__).resolve().parent
ORIGIN=BASE/'REGRAS-Ux-Objetivo.json'
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def get_policy():
 p=json.loads(ORIGIN.read_text(encoding='utf8-sig'.replace('utf8','utf-8')))
 assert p['schema']=='ux-orientada-objetivo/1' and len(p['regras'])==7
 rows=[{**r,'origem':p['origem']} for r in p['regras']]
 for i,t,g in [('UX08','Mineração fica na Biblioteca, sem menu redundante.','Biblioteca única; uma ação; conteúdo central, sem outra janela'),('UX09','Preservar identidade, paleta e topo quando solicitado.','Uma barra de título nativa, identidade glass; sem subsituição de tokens bloqueados'),('UX10','Progresso é baseado em etapas efetivamente concluídas.','Sem percentuais fictícios; contagem por observação persistida'),('UX11','Ferramentas e painéis somente quando necessários à tarefa.','Biblioteca sem Camadas; conteúdo central amplo e controles atingíveis'),('UX12','Hipótese, revisão e aprendizado confirmado ficam separados.','Sem promoção automática ou alteração neural por feedback')]:
  rows.append({'id':i,'regra':t,'gate':g,'origem':'Feedback direto Douglas, 24/12/2026, Biblioteca de mineração'})
 return {'schema':'ux-cromaveu-invariants/2','source_sha256':hashlib.sha256(ORIGIN.read_bytes()).hexdigest(),'rules':rows}
POLICY=get_policy();POLICY_SHA=digest(POLICY)
def gate(d):
 # Typed structural contract, not a generic semantic evaluator.
 expected={'desk','menu','topbars','window_controls','preserve_identity','preserve_palette','palette_changed','identity_changed','progress_source','layers_visible','neural_promotion','scroll_reachable','minimum_width','minimum_height'}
 if set(d)!=expected:raise ValueError('invalid decision schema')
 if d['desk']!='Biblioteca' or d['menu'].count('Biblioteca')!=1 or any('minera' in str(x).lower() for x in d['menu']):raise ValueError('UX08 redundant menu')
 if d['topbars']!=1 or d['window_controls']!=1 or (d['preserve_identity'] and d['identity_changed']) or (d['preserve_palette'] and d['palette_changed']):raise ValueError('UX09 identity or chrome')
 if d['progress_source']!='engine_phase_receipt':raise ValueError('UX10 fake progress')
 if d['layers_visible'] or not d['scroll_reachable'] or d['minimum_width']<1024 or d['minimum_height']<720:raise ValueError('UX04/05/11 work area')
 if d['neural_promotion']:raise ValueError('UX12 no automatic promotion')
 return {'accepted':True,'policy_sha256':POLICY_SHA,'scope':'declared technical decision; DOM verification separate'}
def seed(db):
 from visual_pulse import VisualPulse
 v=VisualPulse(db)
 with v.db() as c:
  c.execute("create table if not exists ux_invariants(id text primary key,policy_sha text not null,origin text not null,body text not null)")
  for x in POLICY['rules']:
   i='ux:v2:'+x['id'];body=json.dumps(x,ensure_ascii=False,sort_keys=True)
   c.execute("insert or ignore into ux_invariants values(?,?,?,?)",(i,POLICY_SHA,x['origem'],body))
   old=c.execute('select policy_sha,body from ux_invariants where id=?',(i,)).fetchone();assert old[0]==POLICY_SHA and old[1]==body,'invariant conflict'
   c.execute("insert or ignore into nodes values(?,?,?)",(i,'ux_invariant',x['regra']))
   c.execute("insert or ignore into edges(src,dst,kind,weight,hard) values(?,?,?,?,1)",('constraint:objective_ux',i,'protege',1.0))
  c.executescript("""CREATE TRIGGER IF NOT EXISTS ux_invariant_no_update BEFORE UPDATE ON ux_invariants BEGIN SELECT RAISE(ABORT,'immutable UX version');END;
CREATE TRIGGER IF NOT EXISTS ux_invariant_no_delete BEFORE DELETE ON ux_invariants BEGIN SELECT RAISE(ABORT,'immutable UX version');END;
CREATE TRIGGER IF NOT EXISTS ux_node_no_update BEFORE UPDATE ON nodes WHEN OLD.kind='ux_invariant' BEGIN SELECT RAISE(ABORT,'immutable UX node');END;
CREATE TRIGGER IF NOT EXISTS ux_node_no_delete BEFORE DELETE ON nodes WHEN OLD.kind='ux_invariant' BEGIN SELECT RAISE(ABORT,'immutable UX node');END;
CREATE TRIGGER IF NOT EXISTS ux_edge_no_update BEFORE UPDATE ON edges WHEN OLD.dst LIKE 'ux:v2:%' BEGIN SELECT RAISE(ABORT,'immutable hard UX edge');END;
CREATE TRIGGER IF NOT EXISTS ux_edge_no_delete BEFORE DELETE ON edges WHEN OLD.dst LIKE 'ux:v2:%' BEGIN SELECT RAISE(ABORT,'immutable hard UX edge');END;""")
 return v

