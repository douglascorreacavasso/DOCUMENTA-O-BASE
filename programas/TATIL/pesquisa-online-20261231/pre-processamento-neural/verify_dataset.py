"""Validate one exported dataset folder; not a training step."""
import collections,json,sys,hashlib
from pathlib import Path
from research import read,validate
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
n,e=read(p/'entities.jsonl'),read(p/'edges.jsonl');ids=validate(n,e)
g=read(p/'source-groups.jsonl');s=read(p/'split.jsonl');m={}
for x in g:
 for sid in x['source_ids']:
  assert sid in ids and ids[sid]['type']=='source' and sid not in m
  m[sid]=(x['id'],x['split'])
assert set(m)=={i for i,x in ids.items() if x['type']=='source'}
sm={x['edge_id']:x for x in s};assert len(sm)==len(s)==len(e)
pairs={}
for x in e:
 a=sm[x['id']];gg={(m[sid][0],m[sid][1]) for sid in x['evidence_source_ids']}
 assert gg=={(a['group_id'],a['split'])}
 k=tuple(sorted((x['source'],x['target'])))
 assert k not in pairs or pairs[k]==a['split']
 pairs[k]=a['split']
 assert a['evaluation_eligible']==(x['evidence_status'] in ('source_report','source_reference'))
r=json.loads((p/'receipt.json').read_text())
assert r['nodes']==len(n) and r['edges']==len(e) and r['sources']==len(m)
assert not r['training'] and not r['live_import']
for name,h in r['files'].items():assert hashlib.sha256((p/name).read_bytes()).hexdigest()==h
print(json.dumps({'valid':True,'nodes':len(n),'edges':len(e),'sources':len(m),'groups':len(g)},ensure_ascii=False))

