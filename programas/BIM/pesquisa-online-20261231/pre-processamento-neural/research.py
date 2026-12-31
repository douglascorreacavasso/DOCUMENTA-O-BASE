"""Prepare research-only datasets. No training, network or live graph IO."""
import collections, hashlib, json, re, unicodedata
from pathlib import Path
from urllib.parse import urlsplit,urlunsplit,parse_qsl,urlencode
TYPES={'source','claim','concept','hypothesis','test','project','document'}
RELATIONS={'pertence_a','observado_em','fundamenta','sugere_teste','avaliaria','investigaria','sugere_hipotese','candidato_consultivo_para','possivel_aplicacao','cites','would_test','proposed_for','reported_from','motivated_by','reports','supported_by','describes','research_for','proposes','possible_application'}
EVIDENCE={'source_report','source_reference','hypothesis_not_validated','not_run','mapping_not_validated','metadata'}
def dump(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def slug(s):return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip('-')
def canonical(url):
 u=urlsplit(url)
 if u.scheme.lower() not in ('http','https') or not u.hostname or u.username or u.password:raise ValueError('invalid source URL')
 host=u.netloc.lower()
 # Keep query parameters unless known non-content UI/tracking selectors.
 q=urlencode([(k,v) for k,v in parse_qsl(u.query,keep_blank_values=True) if k.lower() not in {'hl','tab','utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid'}])
 return urlunsplit((u.scheme.lower(),host,u.path.rstrip('/') or '/',q,''))
def source_id(url):return 'source:'+sha(canonical(url))[:24]
def project_id(label):
 k=slug(label)
 return 'project:'+('oficio-habilidades' if k=='oficio' else k)
def read(p):
 return [json.loads(x) for x in Path(p).read_text(encoding='utf8').splitlines() if x.strip()]
def write(p,rows):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(''.join(dump(a)+'\n' for a in rows),encoding='utf8')
def unique(seq):return [json.loads(v) for v in sorted(set(dump(x) for x in seq))]
def adapt_pt(folder,round_set):
 folder=Path(folder);nodes=read(folder/'entidades.jsonl');edges=read(folder/'relacoes.jsonl')
 src={};alias={};out=[];mapped=[]
 allnodes={x['id']:x for x in nodes}
 assert len(allnodes)==len(nodes)
 style='tipo' in nodes[0]
 node_type=lambda x:x.get('tipo',x.get('type'))
 # Preserve legacy IDs and raw metadata exactly in provenance.
 def provenance(x,rounds):return [dict(round=r,doc=f'rascunhos-preprocessamento/rodadas-{round_set}/entidades.jsonl',legacy_id=x['id'],original=x) for r in rounds]
 for x in nodes:
  t=node_type(x)
  if t=='fonte':
   url=x.get('url',x.get('canonical_url'))
   rr=x.get('rodada')
   if not rr:rr=next((e.get('round') for e in edges if e.get('source_id')==x['id']),None)
   if rr is None:raise ValueError('missing source round')
   s=source_id(url);alias[x['id']]=s;src[x['id']]=s
   out.append(dict(id=s,type='source',label=x.get('titulo',x.get('title')),url=canonical(url),original_urls=[url],source_ids=[s],rights=x.get('licenca',x.get('rights_notes')),provenance=provenance(x,[int(rr)]),evidence_status='source_reference'))
 for x in nodes:
  t=node_type(x)
  if t=='fonte':continue
  rr=x.get('rodada')
  refs=[];rounds=[]
  for e in edges:
   a=e.get('origem',e.get('from'));b=e.get('destino',e.get('to'))
   if x['id'] not in (a,b):continue
   ss=e.get('fonte_id',e.get('source_id'));refs.append(src[ss]);r=e.get('round',allnodes[ss].get('rodada'))
   if r is not None:rounds.append(int(r))
  rounds=sorted(set(rounds or ([int(rr)] if rr else [])))
  if t=='rodada':typ='document';label=x['name'];value=label;status='metadata'
  elif t=='programa':typ='project';label=x.get('rotulo',x.get('label'));value=label;status='metadata'
  elif t=='conceito':
   typ='claim';label=x.get('rotulo',x.get('label'));value=x.get('observacao',x.get('observation'));status='source_report'
  elif t in ('teste','teste_proposto'):typ='test';value=x.get('descricao',x.get('description'));label=value;status='not_run'
  elif t=='hipotese':typ='hypothesis';value=x.get('descricao',x.get('description'));label=value;status='hypothesis_not_validated'
  else:raise ValueError('unknown node type '+t)
  if not value:raise ValueError('missing value')
  i=project_id(label) if typ=='project' else typ+':'+sha(round_set+'|'+x['id'])[:24]
  alias[x['id']]=i
  out.append(dict(id=i,type=typ,label=label,text=value,source_ids=sorted(set(refs)),evidence_status=status,provenance=provenance(x,rounds)))
 for e in edges:
  a=e.get('origem',e.get('from'));b=e.get('destino',e.get('to'));pred=e.get('tipo' if style else 'relation')
  ss=e.get('fonte_id',e.get('source_id'));rr=e.get('round',allnodes[ss].get('rodada'))
  # Original direction/relation retained; normalize status, never create a new asserted edge.
  st={'pertence_a':'metadata','observado_em':'source_report','fundamenta':'source_report','sugere_teste':'not_run','avaliaria':'not_run','investigaria':'not_run','sugere_hipotese':'hypothesis_not_validated','candidato_consultivo_para':'mapping_not_validated','possivel_aplicacao':'mapping_not_validated'}[pred]
  mapped.append(dict(id='edge:'+sha('|'.join((alias[a],pred,alias[b])))[:24],source=alias[a],target=alias[b],relation=pred,evidence_source_ids=[src[ss]],evidence_status=st,provenance=[dict(round=int(rr),doc=f'rascunhos-preprocessamento/rodadas-{round_set}/relacoes.jsonl',legacy_id=e['id'],original=e)]))
 return out,mapped
def merge(nodes,edges):
 ns={};es={}
 for x in nodes:
  i=x['id'];y=ns.get(i)
  if y is None:ns[i]=dict(x);continue
  if x['type']!=y['type']:raise ValueError('ID type collision')
  if x['type'] not in {'source','project'} and x.get('text')!=y.get('text'):raise ValueError('node text collision')
  if x['type']=='source' and x['url']!=y['url']:raise ValueError('source collision')
  for k in ('source_ids','original_urls','provenance'):
   y[k]=unique(y.get(k,[])+x.get(k,[]))
  # Retain richer metadata; provenance preserves conflicting original presentation.
  for k,v in x.items():
   if k not in y or y[k] in (None,'',[],{}):y[k]=v
 for x in edges:
  k=(x['source'],x['relation'],x['target'])
  y=es.get(k)
  if y is None:es[k]=dict(x);continue
  if y['evidence_status']!=x['evidence_status']:raise ValueError('relation evidence collision')
  for key in ('evidence_source_ids','provenance'):y[key]=unique(y.get(key,[])+x.get(key,[]))
 return list(ns.values()),list(es.values())
def validate(nodes,edges):
 ids={}
 for x in nodes:
  i=x.get('id');t=x.get('type')
  if i in ids or not i or t not in TYPES or not i.startswith(t+':'):raise ValueError('node ID/type/duplicate')
  if x.get('evidence_status') not in EVIDENCE:raise ValueError('invalid node status')
  if not isinstance(x.get('source_ids'),list) or not isinstance(x.get('provenance'),list) or not x['provenance']:raise ValueError('missing origin')
  if any(not isinstance(p,dict) or not p.get('doc') or not p.get('round') for p in x['provenance']):raise ValueError('invalid origin')
  if t=='source' and (i!=source_id(x['url']) or x['source_ids']!=[i]):raise ValueError('source id mismatch')
  if t not in ('project','document','source','concept') and (not x.get('text') or not x['source_ids']):raise ValueError('claim/test without content or source')
  if t=='hypothesis' and x.get('evidence_status')!='hypothesis_not_validated':raise ValueError('hypothesis promoted')
  if t=='test' and x.get('evidence_status')!='not_run':raise ValueError('test promoted')
  if t=='claim' and x.get('evidence_status') not in ('source_report','source_reference','metadata'):raise ValueError('invalid claim status')
  ids[i]=x
 def validrefs(refs):return isinstance(refs,list) and all(v in ids and ids[v]['type']=='source' for v in refs)
 for x in nodes:
  if not validrefs(x['source_ids']):raise ValueError('dangling source')
 edgeids=set();triples=set()
 for e in edges:
  k=(e['source'],e['relation'],e['target']);st=e['evidence_status']
  if k[1] not in RELATIONS:raise ValueError('unknown relation')
  if e['id'] in edgeids or k in triples:raise ValueError('edge duplicate')
  if k[0] not in ids or k[2] not in ids:raise ValueError('dangling edge')
  if not e.get('evidence_source_ids') or not validrefs(e['evidence_source_ids']):raise ValueError('missing source evidence')
  if st not in EVIDENCE or not e.get('provenance') or any(not p.get('doc') or not p.get('round') for p in e['provenance']):raise ValueError('invalid evidence')
  if st in ('source_report','source_reference') and any(ids[v]['type'] in ('test','hypothesis') for v in (k[0],k[2])):raise ValueError('unexecuted hypothesis converted to source evidence')
  edgeids.add(e['id']);triples.add(k)
 return ids
class DSU:
 def __init__(self,keys):self.p={k:k for k in keys}
 def find(self,k):
  while self.p[k]!=k:self.p[k]=self.p[self.p[k]];k=self.p[k]
  return k
 def join(self,keys):
  keys=sorted(set(keys))
  if keys:
   root=self.find(keys[0])
   for k in keys[1:]:self.p[self.find(k)]=root
def partitions(nodes,edges,aliases=()):
 ids=validate(nodes,edges);sources={i:x for i,x in ids.items() if x['type']=='source'};d=DSU(sources)
 # Conservative publisher/domain grouping, plus explicit alias groups. Not a claim of bibliographic equivalence.
 family=collections.defaultdict(list); doi=collections.defaultdict(list)
 for i,x in sources.items():
  host=urlsplit(x['url']).hostname.lower().removeprefix('www.')
  family[host].append(i)
  # Merge only explicit DOI text in URL (not guessed from title).
  doi_match=re.search(r'10\.\d{4,9}/[^?#]+',x['url'],re.I)
  if doi_match:
   key=re.sub(r'/(?:full|abstract|pdf)$','',doi_match.group(0).lower()).rstrip('/')
   doi[key].append(i)
 for v in list(family.values())+list(doi.values()):d.join(v)
 for group in aliases:
  if len(group)<2 or any(x not in sources for x in group):raise ValueError('unknown alias')
  d.join(group)
 # Co-citations and inverse-relation pairs must stay together. Project/round hubs alone don't union all works.
 for x in nodes:
  if x['type'] not in ('project','document'):d.join(x['source_ids'])
 by_pair=collections.defaultdict(set)
 for e in edges:
  a,b=e['source'],e['target'];ss=set(e['evidence_source_ids'])
  for v in (a,b):
   if ids[v]['type'] not in ('project','document'):ss.update(ids[v]['source_ids'])
  by_pair[tuple(sorted((a,b)))].update(ss)
 for ss in by_pair.values():d.join(ss)
 groups=collections.defaultdict(list)
 for s in sorted(sources):groups[d.find(s)].append(s)
 result=[];mapping={}
 for members in groups.values():
  gid='work_group:'+sha('|'.join(members))[:24]
  # Fixed seed and complete group assignment; never duplicate or resample to improve score.
  bucket=int(sha('research-v1|'+gid)[:8],16)%100
  split='development' if bucket<70 else 'validation' if bucket<85 else 'evaluation'
  for s in members:mapping[s]=(gid,split)
  result.append(dict(id=gid,source_ids=members,split=split,policy='publisher+co-citation+explicit aliases+unordered endpoints'))
 edge_split=[]
 for e in edges:
  gg={mapping[s] for s in e['evidence_source_ids']}
  if len(gg)!=1:raise ValueError('edge group leakage')
  gid,split=next(iter(gg));edge_split.append(dict(edge_id=e['id'],group_id=gid,split=split,evaluation_eligible=e['evidence_status'] in ('source_report','source_reference')))
 return result,edge_split
if __name__=='__main__':
 base=Path(__file__).parent
 a,b=adapt_pt(base/'input02-05','02-05');c,d=adapt_pt(base.parent/'pesquisa-13-16/rascunhos-preprocessamento/rodadas-13-16','13-16')
 nodes,edges=merge(a+c,b+d);validate(nodes,edges)
 write(base/'owned/entities.jsonl',nodes);write(base/'owned/edges.jsonl',edges)
 groups,split=partitions(nodes,edges)
 print(dump(dict(nodes=len(nodes),edges=len(edges),sources=sum(x['type']=='source' for x in nodes),groups=len(groups),splits=dict(collections.Counter(x['split'] for x in groups)))))

