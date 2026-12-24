from pathlib import Path
import hashlib, shutil
src=Path('source'); dst=Path('candidate')
shutil.copytree(src,dst)
r4=dst/'R4/render_cache.py'; r5=dst/'R5/mini_render.py'; br=dst/'origami_prisma_bridge.py'
old4=hashlib.sha256(r4.read_bytes()).hexdigest(); old5=hashlib.sha256(r5.read_bytes()).hexdigest()
s=r4.read_text()
s=s.replace("LEGACY_GATEWAY_SHA='ebf5d4fcf653df5cf4aeef1c017a3a7f3502b8d0e95747995bf349cf25f70bad'", "LEGACY_GATEWAY_SHA='ebf5d4fcf653df5cf4aeef1c017a3a7f3502b8d0e95747995bf349cf25f70bad'\nR6_GATEWAY_SHA='"+old4+"'")
s=s.replace("(LEGACY_GATEWAY_SHA,digest_bytes(Path(__file__).read_bytes()))","(LEGACY_GATEWAY_SHA,R6_GATEWAY_SHA,digest_bytes(Path(__file__).read_bytes()))")
s=s.replace("if len(data)!=receipt['size_bytes'] or digest_bytes(data)!=receipt['sha256']:raise Corrupt('Render receipt mismatch')\n                m={'schema':'prisma.cache-candidate/1','key':key,'identity':ident,'receipt':receipt}", "m={'schema':'prisma.cache-candidate/1','key':key,'identity':ident,'receipt':receipt}\n                # Validate worker contract BEFORE the stage is created; an invalid receipt\n                # must not poison a cache key or prevent a later legitimate render.\n                r=validate_cache_manifest(m,key,ident)\n                if type(data) is not bytes or len(data)!=r['size_bytes'] or digest_bytes(data)!=r['sha256']:raise Corrupt('Render receipt mismatch')")
r4.write_text(s)
new4=hashlib.sha256(r4.read_bytes()).hexdigest()
r5.write_text(r5.read_text().replace(old4,new4));new5=hashlib.sha256(r5.read_bytes()).hexdigest()
br.write_text(br.read_text().replace(old4,new4).replace(old5,new5))
print(old4,new4,old5,new5)
