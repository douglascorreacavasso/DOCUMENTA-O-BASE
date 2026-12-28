"""CROMAVEU provenance-bound, consultative observation memory. No promotion, feedback or neural training."""
import argparse,hashlib,json,math,pathlib,sqlite3,sys
from contextlib import closing
SCHEMA='cromaveu.mined-observation/1'
CATEGORIES={'design_programas','design_sites','efeitos_glass','estilo_futurista','efeito_neon','ilustracoes','CIS_referencia_base'}
FEATURES={'palette':'Paleta medida','composition':'Composicao e regioes raster','ocr':'OCR: quantidade de caixas','ota':'OTA: aparencia observada','crota':'OCROTA: contorno observado','factories':'Quatro fabricas: hipoteses'}
STYLE_HINTS={'glass':{'efeitos_glass'},'futuristic':{'estilo_futurista','efeito_neon'},'cyberpunk':{'estilo_futurista','efeito_neon'},'illustrated':{'ilustracoes'},'anime':{'ilustracoes'}}
class Rejected(ValueError):pass
def require(b,m):
 if not b:raise Rejected(m)
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(x):return hashlib.sha256(canonical(x).encode()).hexdigest()
def sha(p):
 with pathlib.Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def issha(h):return isinstance(h,str) and len(h)==64 and all(c in '0123456789abcdef' for c in h)
def read(p):
 c=sqlite3.connect(pathlib.Path(p).resolve().as_uri()+'?mode=ro',uri=True,timeout=15);c.row_factory=sqlite3.Row;return c
def connect(p):
 c=sqlite3.connect(p,timeout=15);c.row_factory=sqlite3.Row;c.execute('PRAGMA foreign_keys=ON');c.execute('PRAGMA synchronous=FULL');return c
def descriptor(v):
 r=[x/255 for x in v['rgb_mean']+v['rgb_std']]
 p=v['composition'];f=v['factories']['formulas'];pal=v['palette']
 entropy=-sum(x['fraction']*math.log2(x['fraction']) for x in pal if x['fraction']>0)/3
 width,height=v['analysis_size']
 return [round(float(x),8) for x in r+[p['edge_density'],*p['quadrants'],f['occupancy_box_union'],len(v['regions'])/300,min(len(v['ocr'])/300,1),entropy, min(width,height)/max(width,height)]]
def prepare(source_db,manifest,expected_manifest_sha):
 require(sha(manifest)==expected_manifest_sha,'manifest hash mismatch')
 selected=json.loads(pathlib.Path(manifest).read_text(encoding='utf8'))
 require(isinstance(selected,list) and len(selected)>0,'manifest empty')
 require(len({x['sha'] for x in selected})==len(selected),'duplicate manifest SHA')
 observations=[];checked_pins={}
 with closing(read(source_db)) as c:
  c.execute('BEGIN')
  require(c.execute('pragma integrity_check').fetchone()[0]=='ok','source DB integrity')
  for row in selected:
   h=row['sha'];cat=row['category'];require(issha(h) and cat in CATEGORIES,'invalid SHA/category')
   item=c.execute('select i.*,q.reason as quarantine_reason from items i left join quarantine q using(sha) where i.sha=?',(h,)).fetchone()
   require(item is not None,'unknown mined source')
   require(item['quarantine_reason'] is None and item['state']=='done' and item['error'] is None and item['review']=='hypothesis','not clean unreviewed observation')
   require(item['result'] and sha(item['path'])==h and sha(row['path'])==h,'source file SHA mismatch')
   src_receipt=row.get('receipt_sha',row.get('manifest_sha256'));require(issha(src_receipt),'missing provenance digest')
   v=json.loads(item['result']);f=v['factories']
   require(v['status']=='hypothesis' and v['no_depth_claim'] is True and f['state']=='hypothesis' and f['source_sha256']==h,'result status/source mismatch')
   require(f['receitas']['simulation']['estado']=='simulada_nao_executada','recipe status invalid')
   for pin,value in {**v['pins'],**f['native_pins']}.items():
    require(issha(value),'bad motor pin')
    if pin not in checked_pins:checked_pins[pin]=sha(pin)
    require(checked_pins[pin]==value,'motor pin changed')
   analysis_sha=hashlib.sha256(item['result'].encode()).hexdigest()
   memberships=['palette','composition','ocr','factories']
   if v.get('ota') is not None:memberships.append('ota')
   if v.get('crota') is not None:memberships.append('crota')
   summary={'source_size':v['source_size'],'analysis_size':v['analysis_size'],'palette':v['palette'],'composition':v['composition'],'rgb_mean':v['rgb_mean'],'rgb_std':v['rgb_std'],'region_count':len(v['regions']),'ocr_count':len(v['ocr']),'ota_status':v.get('ota_status'),'ota':v.get('ota'),'crota_status':v.get('crota_status') or ('observed' if v.get('crota') else 'abstained'),'crota':v.get('crota'),'factory_rule_sha':f['regras']['signature'],'formula_observations':f['formulas'],'factory_receipt_sha':digest(f),'factory_state':'hypothesis','recipe_state':'simulated_not_executed','metacognition_count':len(f['metacognicao']['hypotheses']),'no_depth_claim':True}
   data={'schema':SCHEMA,'source_sha':h,'result_sha':analysis_sha,'canonical_result_sha':digest(v),'source_catalog_sha':src_receipt,'curation_hint':cat,'curation_role':'assistant_curated_local_reference_not_human_label','source_provenance':json.loads(item['provenance']),'motor_pins':v['pins'],'factory_pins':f['native_pins'],'memberships':sorted(memberships),'summary':summary,'descriptor':descriptor(v),'review':'hypothesis','owner_approved':False,'promoted':False,'training':False,'feedback':False}
   data['evidence_sha']=digest(data);observations.append(data)
 return observations
def ensure_table(c):
 c.execute("""CREATE TABLE IF NOT EXISTS mined_observations(source_sha TEXT PRIMARY KEY,source_node TEXT UNIQUE NOT NULL REFERENCES nodes(id),observation_node TEXT UNIQUE NOT NULL REFERENCES nodes(id),evidence_sha TEXT UNIQUE NOT NULL,result_sha TEXT NOT NULL,source_catalog_sha TEXT NOT NULL,curation_hint TEXT NOT NULL,role TEXT NOT NULL CHECK(role='machine_observation'),payload TEXT NOT NULL)""")
def node(c,i,k,t):
 c.execute('insert or ignore into nodes values(?,?,?)',(i,k,t));require(tuple(c.execute('select * from nodes where id=?',(i,)).fetchone())==(i,k,t),'node collision')
def edge(c,a,b,k):
 # Directed evidence links are incoming to original routing graph; native router cannot traverse from old nodes into them.
 tup=(a,b,k,1.,0,0,0);c.execute('insert or ignore into edges values(?,?,?,?,?,?,?)',tup)
 require(tuple(c.execute('select * from edges where src=? and dst=? and kind=?',(a,b,k)).fetchone())==tup,'edge collision')
def add(c,data):
 h=data['source_sha'];a='mined-source:'+h;b='mined-observation:'+data['evidence_sha']
 prior=c.execute('select * from mined_observations where source_sha=?',(h,)).fetchone()
 payload=canonical(data)
 if prior:
  require(prior['payload']==payload and prior['source_node']==a and prior['observation_node']==b,'immutable evidence conflict')
  # Still verify all graph nodes and links on replay.
 node(c,a,'referencia_minerada','Fonte local SHA '+h[:16]);node(c,b,'evidencia_observada','Observacao '+data['evidence_sha'][:16])
 edge(c,a,b,'mining_observed_as')
 for k in data['memberships']:
  node(c,'mining-feature:'+k,'modalidade_observada',FEATURES[k]);edge(c,b,'mining-feature:'+k,'mining_descriptor')
 edge(c,b,'pulse:evidence_graph','mining_provenance_anchor')
 edge(c,b,'pulse:comparison_measure','mining_measurement_anchor')
 if not prior:c.execute('insert into mined_observations values(?,?,?,?,?,?,?,?,?)',(h,a,b,data['evidence_sha'],data['result_sha'],data['source_catalog_sha'],data['curation_hint'],'machine_observation',payload))
 return not bool(prior)
def ingest(source_db,graph_db,manifest,manifest_sha):
 obs=prepare(source_db,manifest,manifest_sha)
 with closing(connect(graph_db)) as c,c:
  c.execute('BEGIN IMMEDIATE')
  require(c.execute('pragma integrity_check').fetchone()[0]=='ok','graph integrity')
  ensure_table(c);added=sum(add(c,d) for d in obs)
  require(c.execute('pragma foreign_key_check').fetchone() is None,'graph foreign keys')
  return {'schema':SCHEMA,'manifest_sha':manifest_sha,'sources_verified':len(obs),'inserted':added,'replayed':len(obs)-added,'total_observation_rows':c.execute('select count(*) from mined_observations').fetchone()[0],'nodes':c.execute('select count(*) from nodes').fetchone()[0],'edges':c.execute('select count(*) from edges').fetchone()[0],'weights_changed':False,'feedback_created':False,'promotion':False,'neural_training':False}
def distance(a,b):
 require(len(a)==len(b),'descriptor mismatch')
 # equal-weight normalized scalar descriptor distance; never quality score
 return math.sqrt(sum((x-y)**2 for x,y in zip(a,b))/len(a))
def retrieve(graph_db,source_sha=None,constraints=(),limit=5):
 require(isinstance(limit,int) and 1<=limit<=12,'limit')
 require(isinstance(constraints,(list,tuple,set)) and all(isinstance(k,str) for k in constraints),'constraints')
 with closing(read(graph_db)) as c:
  if not c.execute("select 1 from sqlite_master where type='table' and name='mined_observations'").fetchone():return {'state':'no_observations','references':[],'scope':'consultative only'}
  rows=[json.loads(x[0]) for x in c.execute('select payload from mined_observations order by source_sha')]
 q=None
 if source_sha:
  require(issha(source_sha),'source SHA');q=next((x for x in rows if x['source_sha']==source_sha),None);require(q is not None,'reference not mined')
 hints=set().union(*(STYLE_HINTS.get(k,set()) for k in constraints))
 pool=[x for x in rows if (not hints or x['curation_hint'] in hints) and (q is None or x['source_sha']!=source_sha)]
 if q is not None:
  ranked=sorted([(distance(q['descriptor'],x['descriptor']),x) for x in pool],key=lambda x:(x[0],x[1]['source_sha']))[:limit]
 elif hints:
  # deterministic diverse sample by farthest-first across normalized observed descriptors, not quality.
  ranked=[]
  while pool and len(ranked)<limit:
   best=pool[0] if not ranked else sorted(pool,key=lambda x:(-min(distance(x['descriptor'],y['descriptor']) for _,y in ranked),x['source_sha']))[0]
   ranked.append((None,best));pool.remove(best)
 else:ranked=[]
 references=[{'source_sha':x['source_sha'],'evidence_sha':x['evidence_sha'],'result_sha':x['result_sha'],'curation_hint':x['curation_hint'],'hint_is_not_verified_style':True,'distance':None if d is None else round(d,8),'palette':x['summary']['palette'],'edge_density':x['summary']['composition']['edge_density'],'region_count':x['summary']['region_count'],'factory_state':'hypothesis','owner_approved':False} for d,x in ranked]
 body={'state':'observational_context' if references else 'no_applicable_context','query_sha':source_sha,'style_hints':sorted(hints),'references':references,'scope':'observed descriptors only; label hints are not human approvals, distance is not aesthetic quality, no weights changed','promoted':False,'training':False}
 body['context_sha']=digest(body);return body
def plan_with_evidence(native_root,graph_db,request_id,prompt,intent,constraints=(),source_sha=None,limit=5):
 sys.path.insert(0,str(pathlib.Path(native_root).resolve()))
 from visual_pulse import VisualPulse
 # Actual native planner; abstentions cannot be overridden by observation recall.
 native=VisualPulse(graph_db).plan(request_id,prompt,intent,list(constraints))
 context=retrieve(graph_db,source_sha,native['constraints'],limit) if native['state']=='candidate_plan_only' else {'state':'abstained_by_native','references':[]}
 out={'schema':'cromaveu.native-plan-observation-context/1','native_plan':native,'observational_context':context,'promoted':False,'weights_changed':False,'neural_training':False}
 out['receipt_sha']=digest(out);return out
def main():
 p=argparse.ArgumentParser();p.add_argument('--graph',required=True);s=p.add_subparsers(dest='action',required=True)
 a=s.add_parser('ingest');a.add_argument('--source',required=True);a.add_argument('--manifest',required=True);a.add_argument('--manifest-sha',required=True)
 a=s.add_parser('retrieve');a.add_argument('--source-sha');a.add_argument('--constraints',nargs='*',default=[]);a.add_argument('--limit',type=int,default=5)
 a=s.add_parser('plan');a.add_argument('--native-root',required=True);a.add_argument('--id',required=True);a.add_argument('--prompt',required=True);a.add_argument('--intent',required=True);a.add_argument('--constraints',nargs='*',default=[]);a.add_argument('--source-sha');a.add_argument('--limit',type=int,default=5)
 v=p.parse_args()
 if v.action=='ingest':out=ingest(v.source,v.graph,v.manifest,v.manifest_sha)
 elif v.action=='retrieve':out=retrieve(v.graph,v.source_sha,v.constraints,v.limit)
 else:out=plan_with_evidence(v.native_root,v.graph,v.id,v.prompt,v.intent,v.constraints,v.source_sha,v.limit)
 print(canonical(out))
if __name__=='__main__':main()
