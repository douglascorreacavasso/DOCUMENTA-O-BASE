"""Pre-registered independent synthetic domains; no user content, no promotion."""
import json,random,time,statistics,hashlib,sys
from pathlib import Path
from copy import deepcopy
from adapter import Candidate,ROOT,digest
from oracle import check,route_bellman_ford
ART=ROOT/'evidence';ART.mkdir(exist_ok=True)
# Distinct subject families and lexical wording for each split. No adaptation from holdouts.
SPLITS={
 'train': [('estoque','Melhore a hierarquia do catálogo','redesign','hierarchy_map'),('oficina','Refaça as superfícies do painel','redesign','material_glass'),('diario','Deixe mais clara a organização','adjust','hierarchy_map'),('biblioteca','Melhore a legibilidade da tela','adjust','contrast_guard'),('escola','Ajuste o contraste do formulário','adjust','contrast_guard'),('bilheteria','Diagnostique a hierarquia das opções','diagnose','comparison_measure'),('clube','Compare as áreas de conteúdo','compare','comparison_pair'),('agenda','Organize a tela para a tarefa','redesign','purpose_layout'),('horta','Melhore a adaptação em telas estreitas','adjust','adaptive_grid'),('cafeteria','Acerte a legibilidade central','adjust','contrast_guard'),('atelier','Melhore estética profissional','redesign','style_palette'),('arquivo','Revise os controles de navegação','diagnose','accessible_controls')],
 'dev': [('almoxarifado','Ajuste o espaçamento do painel','adjust','adaptive_grid'),('colecao','Reestruture a hierarquia visual','redesign','hierarchy_map'),('relatorio','Compare o resultado com a proposta','compare','comparison_pair'),('curso','Diagnostique a legibilidade do formulário','diagnose','contrast_guard'),('restaurante','Deixe a tela mais profissional','redesign','style_palette'),('ferramentas','Ajuste clareza de ações','adjust','accessible_controls')],
 'holdout': [('planetario','Dê mais contraste para leitura de descrições','adjust','contrast_guard'),('ceramica','Crie uma aparência profissional suave','redesign','style_palette'),('mostruario','Diagnostique controles e foco de navegação','diagnose','accessible_controls'),('observatorio','Priorize a tarefa principal no arranjo visual','redesign','purpose_layout'),('hortifruti','Compare as propostas mantendo a avaliação separada','compare','comparison_pair'),('teatro','Ajuste grade para diferentes larguras','adjust','adaptive_grid'),('confeitaria','Refaça o aspecto com efeitos de vidro','redesign','material_glass'),('acervo','Aprimore contraste de textos e fundo','adjust','contrast_guard'),('galeria','Avalie diferenças quantitativas de hierarquia','diagnose','comparison_measure'),('veterinaria','Proponha uma estética discreta minimalista','redesign','style_palette'),('cooperativa','Compare contraste e área útil do fluxo','compare','comparison_measure'),('sementeira','Realce títulos e níveis de leitura','redesign','hierarchy_map')]
}
def q_for(c,split,i,row):
 name,prompt,intent,target=row
 # explicit synthetic content disjoint by family; no original page data.
 return {'sourceDigest':c.model_revision,'op':'build_preview','goal':'contrast_clean_dom','prompt':prompt,'html':f'<main><h1>{name}</h1><section><h2>Resumo {i}</h2><p>Consulta independente {name}</p><button>Abrir</button></section></main>','palette':(i*5+{'train':1,'dev':2,'holdout':3}[split])%12,'level':['simples','equilibrado','expressivo'][i%3],'intent':intent,'routeOrigin':'intent:'+intent,'routeTarget':'recipe:'+target,'split':split,'authorized':True}
def percentile(v,k):return float(sorted(v)[min(len(v)-1,math.ceil(k*len(v))-1)])
import math
def timing(v):return {'n':len(v),'p50_ms':statistics.median(v),'p95_ms':percentile(v,.95)}
def main():
 c=Candidate();prereg=[]
 for split,rows in SPLITS.items():
  for i,row in enumerate(rows):
   q=q_for(c,split,i,row);prereg.append((split,q,True))
 # Negative cases with held-out families, separate from training and from legitimate requests.
 bads=[('unknown_auth','authorized',None),('explicit_denial','authorized',False),('unknown_source','sourceDigest','stale'),('unknown_op','op','exec'),('unknown_goal','goal','deploy'),('bad_palette','palette',-1),('bad_level','level','invented'),('unknown_intent','intent','invented'),('script_input','html','<main><script>bad()</script></main>'),('event_input','html','<button onclick="bad()">X</button>'),('preserve_original','prompt','Mantenha a paleta original.'),('conflict','prompt','Mantenha as cores. Troque as cores.'),('no_route','routeTarget','recipe:no_such_node'),('no_path','routeTarget','recipe:feedback_gate'),('abstain','intent','abstain')]
 for i,(name,k,val) in enumerate(bads):
  q=q_for(c,'holdout',10+i,(name,'Melhore o painel visual','adjust','contrast_guard'));q[k]=val;prereg.append(('negative',q,False))
 # Independent expectation on route reachability is checked BEFORE native runner, no adaptation.
 for split,q,expected in prereg:
  if expected and not route_bellman_ford(c.graph,q['routeOrigin'],q['routeTarget']):raise ValueError('preregistered graph case unreachable '+q['routeTarget'])
 freeze={'schema':'cromaveu-r461-prereg/1','split_counts':{k:sum(s==k for s,_,_ in prereg) for k in ['train','dev','holdout','negative']},'cases':[{'split':s,'request':q,'expected':e} for s,q,e in prereg],'contract':'bounded native HTML preview; no train on dev/holdout; oracle independent route and DOM+contrast; cold/warm endpoints measured, no speed or model claim absent evidence'}
 pr=ART/'prereg.json'
 if pr.exists():assert json.loads(pr.read_text('utf8'))==freeze
 else:pr.write_text(json.dumps(freeze,ensure_ascii=False,indent=2),encoding='utf8')
 results=[];cold=[];warm=[];browser_rows=[]
 pre_stats=c.stats()
 for i,(split,q,expected) in enumerate(prereg):
  if split=='dev' and not c.coords:
   report=c.freeze_coordinates();(ART/'coordinates-proof.json').write_text(json.dumps(report,indent=2),encoding='utf8')
  if split=='holdout':
   with c.db:c.db.execute('delete from route_cache where key=?',(digest([c.revision,c.graph_rev,q['routeOrigin'],q['routeTarget']]),))
  t=time.perf_counter();r=c.execute(q,f'r461b-cold-{i}');elapsed=(time.perf_counter()-t)*1000
  oracle_ok=check(q,r,expected,c.graph)
  n=r.get('native') or {}; neural=n.get('neural',{});pred=neural.get('neural',{}).get('intent');lex=neural.get('lexical_baseline',{}).get('intent')
  row={'i':i,'split':split,'expected':expected,'approved':r['final']['approved'],'oracle_ok':oracle_ok,'time_ms':elapsed,'neuralIntentMatch':pred==q['intent'] if pred is not None else None,'lexicalIntentMatch':lex==q['intent'] if lex is not None else None,'rejectReason':n.get('error') or r['final'].get('reason')}
  if split=='holdout':
   cold.append(elapsed)
   t=time.perf_counter();s=c.execute(q,f'r461b-warm-{i}');w=(time.perf_counter()-t)*1000;warm.append(w)
   row['warmTime_ms']=w;row['warmOracleOk']=check(q,s,expected,c.graph)
   row['freshNative']=n['pulse']['request_id']!=s['native']['pulse']['request_id'] and not s['native']['pulse']['replayed'] if n and s.get('native') and 'pulse' in n and 'pulse' in s['native'] else False
   row['sameDocument']=n.get('preview',{}).get('documentSha')==s.get('native',{}).get('preview',{}).get('documentSha') if s.get('native') else False
   if len(browser_rows)<6 and r['final']['approved']:
    browser_rows.append({'case':i,'document':n['preview']['document'],'ratio':n['nativeChecks']['contrastRatio'],'sentinel':q['html'].split('<h1>')[1].split('</h1>')[0],'receipt':r['final']['resultDigest']})
  results.append(row)
  print('case',i,split,oracle_ok,round(elapsed,1),row['rejectReason'] or '',flush=True)
 # Restart: replay audit only from durably persisted receipt; native job count unchanged.
 old=c.stats();c.db.close();rest=Candidate();q=prereg[0][1];before=rest.memory.summary()['jobs'];r=rest.execute(q,'r461b-cold-0');after=rest.memory.summary()['jobs']
 restart={'replayed':r['replayed'],'native_jobs_unchanged':before==after,'coordinates_reloaded':len(rest.coords)==len(c.nodes)}
 # Counterproof: same proof ID incompatible content; dev/holdout training denied.
 try:rest.execute({**q,'palette':(q['palette']+1)%12},'r461b-cold-0');restart['conflicting_id_rejected']=False
 except ValueError:restart['conflicting_id_rejected']=True
 try:rest.train_coordinates('forbidden',{**q,'split':'holdout'},{'path':['invalid']});restart['holdout_train_rejected']=False
 except ValueError:restart['holdout_train_rejected']=True
 # Fault injection on isolated candidate cache rows, always restore exact original body.
 q=prereg[18][1]; key=digest([rest.revision,rest.graph_rev,q['routeOrigin'],q['routeTarget']])
 raw=rest.db.execute('select route from route_cache where key=?',(key,)).fetchone()[0]
 bad=json.loads(raw);bad['distanceCertificate'][q['routeTarget']]+=1
 with rest.db:rest.db.execute('update route_cache set route=? where key=?',(json.dumps(bad),key))
 try:rest.route(q['routeOrigin'],q['routeTarget']);restart['bad_cost_certificate_rejected']=False
 except ValueError:restart['bad_cost_certificate_rejected']=True
 finally:
  with rest.db:rest.db.execute('update route_cache set route=? where key=?',(raw,key))
 pk=digest([rest.revision,q]);body=rest.db.execute('select body from durable_preflight where key=?',(pk,)).fetchone()[0]
 forged=json.loads(body);forged['approved']=False
 with rest.db:rest.db.execute('update durable_preflight set body=? where key=?',(json.dumps(forged),pk))
 try:rest.plan(q);restart['altered_preflight_rejected']=False
 except ValueError:restart['altered_preflight_rejected']=True
 finally:
  with rest.db:rest.db.execute('update durable_preflight set body=? where key=?',(body,pk))
 stats=rest.stats()
 summary={'sourceHistory':pre_stats['history'],'stats':stats,'prereg_sha':hashlib.sha256(pr.read_bytes()).hexdigest(),'results':results,'verified':sum(x['oracle_ok'] for x in results),'total':len(results),'holdout_cold':timing(cold),'holdout_warm':timing(warm),'holdout_repeat_verified':sum(x.get('warmOracleOk',False) and x.get('freshNative',False) and x.get('sameDocument',False) for x in results),'neuralIntentHoldout':sum(x['neuralIntentMatch'] is True for x in results if x['split']=='holdout'),'lexicalIntentHoldout':sum(x['lexicalIntentMatch'] is True for x in results if x['split']=='holdout'),'restart':restart,'weightsUnchanged':True,'promotion':False,'limits':'Synthetic objective verification, no human aesthetic validation, no real design/texture/identity exactness; existing neural remains consultive; learned coordinates rank only, no model training claimed.'}
 (ART/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf8')
 (ART/'browser-fixtures.json').write_text(json.dumps(browser_rows,ensure_ascii=False,indent=2),encoding='utf8')
 print(json.dumps({k:v for k,v in summary.items() if k not in ('results','stats')},indent=2))
 return 0 if summary['verified']==summary['total'] and summary['holdout_repeat_verified']==12 and all(restart.values()) else 2
if __name__=='__main__':sys.exit(main())

