import base64,hashlib,importlib.util,json,subprocess,copy
from pathlib import Path
from PIL import Image
import render_library as R
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest();canon=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
pin=P/'player'/'project_store.py';assert sha(pin.read_bytes())=='d19ace5f631c5f7bfec4e2be61d29639273788b320740ab7845feb850b225648'
spec=importlib.util.spec_from_file_location('player_store_pin',pin);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
A=P/'player'/'animation_assembly.js';M=P/'player'/'component_memory.js'
assert sha(A.read_bytes())=='73ffba9a9648b3e7b5b69085a25cbab4977849466d8bd866e98222c41bc248f7' and sha(M.read_bytes())=='cc8cc49e7bededfbff96f88e157ff695ce0b5ffe9ce9434b6bd627d8b9617708'
NODE=r"""const fs=require('fs'),A=require(process.argv[1]),M=require(process.argv[2]);const p=JSON.parse(fs.readFileSync(0,'utf8'));const out={};for(const c of p.clips){const urls=c.frames.map(f=>'data:image/png;base64,'+p.blobs[f.sha256]);const assigned=A.assign({},'jogador','parado',urls);const component=M.validate({type:'player-component-v1',version:1,name:c.id,source:{id:'nerael-reactions',name:'NERAEL reactions'},parts:{sprites:assigned}},()=>{throw Error('unexpected material')});if(JSON.stringify(component.parts.sprites.jogador.quadros.parado)!==JSON.stringify(urls))throw Error('component changed');out[c.id]=component;}console.log(JSON.stringify(out));"""
def payload(catalog,manifest,receipts,bank):
 R.validate(manifest)
 if type(catalog) is not list or len(catalog)!=100 or len({x['id'] for x in catalog})!=100:raise ValueError('catalogue cardinality')
 ids={x['id'] for x in catalog};clips={x['id']:x for x in manifest['clips']}
 if not set(clips)<=ids or set(clips)!=set(receipts):raise ValueError('receipt coverage')
 blobs={}
 for c in clips.values():
  receipt=receipts[c['id']]
  if not all(receipt.get(k) is True for k in ('rgba_exact','alpha_exact','bbox_exact')) or receipt['audio_streams']!=0 or receipt['frames']!=len(c['frames']) or receipt['duration_ms']!=sum(f['duration_ms'] for f in c['frames']):raise ValueError('unverified clip')
  for f in c['frames']:
   b=R.load_frame(f['sha256'],bank);blobs[f['sha256']]=base64.b64encode(b).decode()
 results=json.loads(subprocess.run(['node','-e',NODE,str(A),str(M)],input=canon({'clips':list(clips.values()),'blobs':blobs}),capture_output=True,check=True).stdout)
 entries={}
 for x in catalog:
  ident=x['id']; common={k:x[k] for k in ('id','ordinal','category','trigger','route')}
  if ident in clips:
   c=clips[ident]; original=x.get('original_art') is True
   if original:common.update(art_provenance='imagegen_original',visual_qa=x.get('visual_qa','revisao artistica relatada'))
   entries[ident]={**common,'status':'renderizado_original_experimental' if original else 'renderizado_composto_experimental','manifest':c,'component':results[ident],'receipt':receipts[ident]}
  else:entries[ident]={**common,'status':'nao_demonstrado','reason':x.get('reason','arte e validacao pendentes')}
 return {'schema':'player.reaction-library/1','entries':entries,'asset_count':len(blobs),'rendered':len(clips)}
class LibraryStore:
 def __init__(self,root,output):
  self.store=m.ProjectStore(root,output);self.id='nerael-reacts-candidate'
 def put(self,payload,expected):
  digest=sha(canon(payload));old=None
  try:old=self.store.read(self.id)
  except m.StoreError as e:
   if e.status!=404:raise
  if old and old['content_sha256']==digest:return old,False
  if expected!=(old['_rev'] if old else 0):raise ValueError('revision conflict')
  if old:
   for k,v in old['library']['entries'].items():
    if k not in payload['entries'] or (v['status'].startswith('renderizado_') and v!=payload['entries'][k]):raise ValueError('existing rendered reaction changed/lost')
  return self.store.save({'id':self.id,'nome':'NERAEL biblioteca candidata','_rev':expected,'content_sha256':digest,'library':payload}),True
 def read(self):return self.store.read(self.id)
