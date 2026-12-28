"""Candidate HTTP adapter for real R4 Handler; no HTTP evidence-write endpoint."""
import collections,json,sqlite3
from contextlib import closing
from mined_memory import read,canonical,digest,plan_with_evidence,retrieve,require
def summary(graph):
 with closing(read(graph)) as c:
  if not c.execute("select 1 from sqlite_master where type='table' and name='mined_observations'").fetchone():
   return {'schema':'cromaveu.mined-memory-summary/1','observations':0,'state':'not_indexed','promotion':False,'training':False}
  rows=list(c.execute('select source_sha,evidence_sha,role,payload from mined_observations'))
  tags=collections.Counter();mods=collections.Counter();abst=collections.Counter()
  for row in rows:
   q=json.loads(row['payload']);verify=dict(q);h=verify.pop('evidence_sha')
   require(h==row['evidence_sha']==digest(verify) and q['source_sha']==row['source_sha'] and row['role']=='machine_observation','observation digest')
   tags.update([q['curation_hint']]);mods.update(q['memberships'])
   if q['summary']['ota_status']=='abstained':abst.update(['ota'])
   if q['summary']['crota_status']=='abstained':abst.update(['crota'])
  return {'schema':'cromaveu.mined-memory-summary/1','observations':len(rows),'state':'consultative_observations','curation_hints':dict(tags),'modalities':dict(mods),'abstentions':dict(abst),'role':'machine_observation','human_approvals':0,'promotion':False,'training':False,'scope':'quantified observation and retrieval, not neural training or validated style labels'}
def evidence_plan(handler,native_root):
 if not handler.local() or handler.headers.get('Origin')!=f'http://127.0.0.1:{handler.server.server_port}':return handler.j(403,{'error':'local_origin'})
 try:
  n=int(handler.headers.get('Content-Length',0));require(2<=n<=30000 and handler.headers.get('Content-Type')=='application/json','scope')
  q=json.loads(handler.rfile.read(n));require(isinstance(q,dict) and {'request_id','prompt','intent'}<=set(q)<={'request_id','prompt','intent','constraints','source_sha','limit'},'fields')
  from visual_pulse import LABELS,INTENTS,validid
  require(validid(q['request_id']) and isinstance(q['prompt'],str) and 1<=len(q['prompt'])<=10000 and q['intent'] in INTENTS,'plan input')
  cc=q.get('constraints',[]);limit=q.get('limit',5);require(isinstance(cc,list) and all(isinstance(x,str) and x in LABELS for x in cc) and type(limit) is int and 1<=limit<=12,'constraints/limit')
  db=handler.server.data/'visual-design-pulses.sqlite'
  # Validate source before creating a native plan job, including invalid source attempts.
  if 'source_sha' in q:
   require(isinstance(q['source_sha'],str) and q['source_sha'],'source SHA');retrieve(db,q['source_sha'],cc,limit)
  return handler.j(200,plan_with_evidence(native_root,db,**q))
 except (ValueError,TypeError,KeyError,sqlite3.Error) as e:return handler.j(422,{'error':str(e)[:180]})
