import io,json,hashlib,copy,tempfile
from pathlib import Path
from PIL import Image
import render_library as R
import reaction_library_store as L
P=Path(__file__).resolve().parent
root=P/'synthetic-regression';root.mkdir(exist_ok=False)
bank=root/'frames';bank.mkdir();frames=[]
# Synthetic fixture only: transparent 16x16 and opaque colored rectangle shifts, no original pet pixels.
for i in range(4):
 im=Image.new('RGBA',(16,16),(0,0,0,0))
 for y in range(5,10):
  for x in range(2+i,6+i):im.putpixel((x,y),(40+i*30,120,180,255))
 b=io.BytesIO();im.save(b,format='PNG');d=b.getvalue();h=hashlib.sha256(d).hexdigest();(bank/(h+'.png')).write_bytes(d);frames.append({'sha256':h,'duration_ms':[80,120,140,220][i]})
mf={'schema':'prisma.rgba-sequence-library/1','clips':[{'id':'fixture_001','frames':frames}]};R.validate(mf);cache=root/'cache';cache.mkdir(mode=0o700)
q=R.Candidate(root/'native',fixture_fn=lambda *x:None)
try:
 key,receipt,hit=R.render(cache,q,mf['clips'][0],bank,8*1024*1024);assert not hit and receipt['rgba_exact'] and receipt['audio_streams']==0 and receipt['duration_ms']==560
 key2,receipt2,hit=R.render(cache,q,mf['clips'][0],bank,8*1024*1024);assert hit and key==key2 and receipt==receipt2
finally:q.close()
catalog=[{'id':f'fixture_{i:03d}','ordinal':i,'category':'fixture','trigger':'synthetic','route':'fixture'} for i in range(1,101)]
data=L.payload(catalog,mf,{'fixture_001':receipt},bank);s=L.LibraryStore(root/'store',root/'output');p,new=s.put(data,0);assert new and p['_rev']==1 and p['library']['rendered']==1 and len(p['library']['entries'])==100
p2,new=s.put(data,1);assert not new and p2['_rev']==1 and len(s.store.list())==1
# Corrupt only this disposable fixture cache; it must refuse rather than re-encode.
fixture=cache/(key+'.apng');fixture.write_bytes(b'corrupted synthetic cache')
try:R.render(cache,q,mf['clips'][0],bank,8*1024*1024)
except (ValueError,AssertionError):pass
else:raise AssertionError('corrupt cache accepted')
assert fixture.read_bytes()==b'corrupted synthetic cache'
assert s.read()['library']['entries']['fixture_001']['component']['type']=='player-component-v1'
output={'fixture_only':True,'render':receipt,'verified_cache_hit':True,'store_reopen':True,'idempotent':True,'existing_registry_count':1,'catalog_count':100,'corrupt_cache_refused':True}
(root/'synthetic-proof.json').write_text(json.dumps(output,indent=2))
print(json.dumps(output))
