"""Prepare a private, isolated CROMAVEU evaluation copy from exact local source pins.
No downloads, no stable promotion, no source modification."""
import argparse,hashlib,json,shutil,sqlite3
from pathlib import Path
R=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--native-candidate',type=Path,required=True)
p.add_argument('--graph-db',type=Path,required=True)
p.add_argument('--factory-repos-root',type=Path,required=True)
p.add_argument('--output',type=Path,required=True)
a=p.parse_args()
dest=a.output.resolve()
if dest.exists():raise SystemExit('Saída deve ser nova. Nenhuma substituição automática.')
src=json.loads((R/'SOURCE-PINS.json').read_text('utf8'));pins=json.loads((R/'FACTORY-PINS.json').read_text('utf8'))
native=a.native_candidate.resolve()
g=a.factory_repos_root.resolve()
dirs={'F-brica-de-Receitas':next(x for x in g.iterdir() if x.name.startswith('F') and x.name.endswith('brica de Receitas')),'F-brica-de-Regras':next(x for x in g.iterdir() if x.name.startswith('F') and x.name.endswith('brica de Regras')),'FABRICA_DE_FORMULAS':g/'FABRICA_DE_FORMULAS','Fabrica_Metacognicao':g/'Fabrica_Metacognicao'}
pending=[]
for path,sha in src['sources'].items():
 if not path.startswith('native/'):continue
 rel=path.removeprefix('native/')
 if rel=='neural_design/R2/generate_corpus.py':rel='neural_design/generate_corpus.py'
 b=(native/rel).read_bytes()
 if hashlib.sha256(b).hexdigest()!=sha:raise SystemExit('Pin divergente '+rel)
 pending.append((path,b))
for pin in pins:
 b=(dirs[pin['repo']]/pin['path']).read_bytes()
 if hashlib.sha256(b).hexdigest()!=pin['sha256'] or hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()!=pin['blob']:raise SystemExit('Factory pin divergente '+pin['dest'])
 pending.append(('factories/'+pin['dest'],b))
graph=a.graph_db.resolve()
old=sqlite3.connect(graph.as_uri()+'?mode=ro',uri=True)
counts={t:old.execute('select count(*) from '+t).fetchone()[0] for t in ['nodes','edges','jobs','feedback','changes']}
# preserve actual history, never pretend another database is the historical proof source.
dest.mkdir()
try:
 for path,b in pending:
  f=dest/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
 (dest/'factories'/'manifest.json').write_text(json.dumps(pins,indent=2),encoding='utf8')
 db=sqlite3.connect(dest/'native-pulses.sqlite');old.backup(db);db.close()
 src['history_identical_counts_to_published']=counts==src['historical_counts'];src['historical_counts']=counts
 src['sources']['native-pulses.sqlite']=hashlib.sha256((dest/'native-pulses.sqlite').read_bytes()).hexdigest()
 (dest/'SOURCE-PINS.json').write_text(json.dumps(src,indent=2),encoding='utf8')
 for name in ['adapter.py','oracle.py','benchmark.py','browser_verify.py','demo.py','PORTABLE-CONTRACT.json','LAUNCH-R461B-QA.cmd']:
  if (R/name).exists():shutil.copy2(R/name,dest/name)
 print(json.dumps({'candidate':str(dest),'history':counts,'next':'python -B benchmark.py (fresh synthetic trial only)'},indent=2))
finally:old.close()

