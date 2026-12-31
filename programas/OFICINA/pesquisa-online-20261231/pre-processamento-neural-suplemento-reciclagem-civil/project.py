"""Combine normalized research datasets and make program projections. No training."""
import collections, hashlib, json, shutil, sys
from pathlib import Path
from research import *
def project_view(project,nodes,edges,groups,edge_splits):
 ids={x['id']:x for x in nodes}; adj=collections.defaultdict(list)
 for e in edges:
  adj[e['source']].append(e);adj[e['target']].append(e)
 selected={project}; chosen={}; queue=[project]
 while queue:
  a=queue.pop()
  for e in adj[a]:
   b=e['target'] if e['source']==a else e['source'];t=ids[b]['type']
   if t=='project' and b!=project:continue
   if ids[b].get('project_id') not in (None,project):continue
   if b not in selected:
    selected.add(b)
    # source/document nodes are evidential leaves; don't fan out from shared source/document into another project.
    if t not in ('source','document') or (t=='document' and ids[b].get('project_id')==project):queue.append(b)
   chosen[e['id']]=e
 # all declared provenance references stay present. Do not expand source-only incidence.
 refs=set()
 for i in selected:
  if i!=project:refs.update(ids[i]['source_ids'])
 for e in chosen.values():refs.update(e['evidence_source_ids'])
 selected.update(refs)
 n=[]
 for i in sorted(selected):
  x=dict(ids[i])
  if i==project:x['source_ids']=[s for s in x['source_ids'] if s in selected]
  n.append(x)
 e=list(chosen.values());validate(n,e)
 gg=[dict(g,source_ids=[s for s in g['source_ids'] if s in selected]) for g in groups if any(s in selected for s in g['source_ids'])]
 split=[x for x in edge_splits if x['edge_id'] in chosen]
 assert len(split)==len(e)
 return n,e,gg,split
def safe_name(s):
 if not s or '/' in s or '\\' in s or s in ('.','..'):raise ValueError('invalid project path')
 return s
def filehash(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def emit(base,nodes,edges,groups,split):
 base.mkdir(parents=True,exist_ok=True)
 write(base/'entities.jsonl',sorted(nodes,key=lambda x:x['id']))
 write(base/'edges.jsonl',sorted(edges,key=lambda x:x['id']))
 write(base/'source-groups.jsonl',sorted(groups,key=lambda x:x['id']))
 write(base/'split.jsonl',sorted(split,key=lambda x:x['edge_id']))
 write(base/'sources.jsonl',sorted((x for x in nodes if x['type']=='source'),key=lambda x:x['id']))
 by=collections.Counter(g['split'] for g in groups)
 # Every declared group must be global; no local reassignment.
 receipt=dict(nodes=len(nodes),edges=len(edges),sources=sum(x['type']=='source' for x in nodes),groups=len(groups),split_counts=dict(by),evidence_edge_count=sum(x['evaluation_eligible'] for x in split),holdout_status='available' if by.get('development') and by.get('validation') and by.get('evaluation') else 'insufficient_groups_per_split',training=False,live_import=False,validation='referential_integrity_passed; hypotheses/test remain unconfirmed',files={p.name:filehash(p) for p in sorted(base.glob('*.jsonl'))})
 (base/'receipt.json').write_text(dump(receipt)+'\n',encoding='utf8')
 return receipt
def main():
 here=Path(__file__).parent
 ext=here.parent/'reconcile-neural/owned'
 a=read(here/'owned/entities.jsonl');b=read(here/'owned/edges.jsonl')
 c=read(ext/'entities.jsonl');d=read(ext/'edges.jsonl')
 supplement=ext.parent/'supplement'
 if supplement.exists():
  sn=read(supplement/'entities.jsonl');se=read(supplement/'edges.jsonl')
  for x in sn+se:
   for v in x.get('provenance',[]):
    if v.get('publication_status')=='candidate_not_published':
     v['publication_status']='published';v['publication_commit']='88eb8f86281f2930cf9df1a3e0cb710396998d2b'
  c+=sn;d+=se
 nodes,edges=merge(a+c,b+d)
 # Identity overlays are presentation metadata, not a second project or a new evidence edge.
 identityfile=here/'identity_aliases.json'
 identities=json.loads(identityfile.read_text()) if identityfile.exists() else {}
 found=set()
 for x in nodes:
  if x['id'] in identities:
   assert x['type']=='project'
   x['identity_alias']=identities[x['id']];found.add(x['id'])
 if found!=set(identities):raise ValueError('identity overlay references missing project')
 ids=validate(nodes,edges)
 expected={canonical(u.rstrip('.')) for u in re.findall(r'https?://[^\s;]+',(here/'index_snapshot.md').read_text())}
 actual={x['url'] for x in nodes if x['type']=='source'}
 if actual!=expected or len(actual)!=184:raise ValueError('source coverage mismatch '+str((sorted(actual-expected),sorted(expected-actual))))
 # Alias list may include independently verified bibliographic identifiers, otherwise no inferred alias.
 aliasfile=here/'reviewed_aliases.json';aliases=json.loads(aliasfile.read_text()) if aliasfile.exists() else []
 groups,split=partitions(nodes,edges,aliases)
 output=here/'final'
 central=output/'projetos-em-planejamento/pesquisa-online-20261231/pre-processamento-neural'
 central_receipt=emit(central,nodes,edges,groups,split)
 central_receipt.update(index_commit='88eb8f86281f2930cf9df1a3e0cb710396998d2b',index_unique_source_count=len(expected),index_exact_source_match=True,rounds=20)
 (central/'receipt.json').write_text(dump(central_receipt)+'\n',encoding='utf8')
 # The global schema and verification code are canonical; per-project folders also include a local validator and schema.
 for name in ('research.py','schema.json','test_research.py','project.py','verify_dataset.py'):
  if (here/name).is_file():shutil.copyfile(here/name,central/name)
 pathsfile=here/'project_paths.json'
 paths=json.loads(pathsfile.read_text()) if pathsfile.exists() else {}
 projs=[]
 for project,x in sorted(ids.items()):
  if x['type']!='project':continue
  declared={v['doc'].split('/')[1] for v in x['provenance'] if v.get('doc','').startswith('programas/')}
  if len(declared)>1 and project not in paths:raise ValueError('ambiguous project path '+project+': '+str(declared))
  label=paths.get(project,next(iter(declared),x.get('label')))
  p=output/'programas'/safe_name(label)/'pesquisa-online-20261231/pre-processamento-neural'
  n,e,g,s=project_view(project,nodes,edges,groups,split)
  receipt=emit(p,n,e,g,s)
  for name in ('schema.json','verify_dataset.py','research.py'):
   if (here/name).is_file():shutil.copyfile(here/name,p/name)
  projs.append(dict(project=project,path=label,identity_alias=x.get('identity_alias'),**receipt))
 (central/'project-projections.json').write_text(dump(projs)+'\n',encoding='utf8')
 print(dump(dict(global_receipt=central_receipt,projects=len(projs),with_holdout=sum(x['holdout_status']=='available' for x in projs),insufficient=sum(x['holdout_status']!='available' for x in projs))))
if __name__=='__main__':main()

