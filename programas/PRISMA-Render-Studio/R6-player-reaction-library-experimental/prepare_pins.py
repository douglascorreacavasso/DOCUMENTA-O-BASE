"""Copy exact pre-existing source modules from authorized local checkouts, no download."""
from pathlib import Path
import argparse,hashlib
p=argparse.ArgumentParser();p.add_argument('--player-checkout',type=Path,required=True);p.add_argument('--documenta-checkout',type=Path,required=True)
a=p.parse_args();root=Path(__file__).resolve().parent
items=[
(a.player_checkout/'PROGRAMA_V1/web/engines/animation_assembly.js','player/animation_assembly.js','73ffba9a9648b3e7b5b69085a25cbab4977849466d8bd866e98222c41bc248f7'),
(a.player_checkout/'PROGRAMA_V1/web/engines/component_memory.js','player/component_memory.js','cc8cc49e7bededfbff96f88e157ff695ce0b5ffe9ce9434b6bd627d8b9617708'),
(a.player_checkout/'PROGRAMA_V1/project_store.py','player/project_store.py','d19ace5f631c5f7bfec4e2be61d29639273788b320740ab7845feb850b225648'),
(a.documenta_checkout/'programas/PRISMA-Render-Studio/R3/local_render.py','prisma/R3/local_render.py','18622067fc3b5f30c410c1854adad5ca2003485c1e320f4a4b7012d80f191a03'),
(a.documenta_checkout/'programas/PRISMA-Render-Studio/R4/render_cache.py','prisma/R4/render_cache.py','ebf5d4fcf653df5cf4aeef1c017a3a7f3502b8d0e95747995bf349cf25f70bad')]
prepared=[]
for src,dst,want in items:
 b=src.read_bytes()
 if hashlib.sha256(b).hexdigest()!=want:raise SystemExit('Source pin mismatch: '+dst)
 target=root/dst
 if target.exists() and target.read_bytes()!=b:raise SystemExit('Refuse overwrite: '+dst)
 prepared.append((target,b))
for dst,b in prepared:
 if not dst.exists():
  dst.parent.mkdir(parents=True,exist_ok=True)
  with dst.open('xb') as f:f.write(b)
print('Source pins verified: ',len(prepared))
