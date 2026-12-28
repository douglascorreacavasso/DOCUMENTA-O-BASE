"""Private raster descriptor experiment. No OCR, inferred UI roles or screenshot fidelity claims."""
import hashlib,io,json,math,zipfile,time,statistics
from pathlib import Path
import numpy as np
from PIL import Image
EXPECTED="172c8782ada7cb844c7386103eee862962b91352b6a7fe8fb657b39b3b2e7357"
COMMIT="ca7b6c12147cf067985631fb8b5a68e89465ee00"
def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
def digest(x):return sha(canonical(x))
def descriptor(im):
 rgba=np.asarray(im.convert("RGBA").resize((192,192),Image.Resampling.LANCZOS),dtype=np.float64)/255.
 alpha=rgba[:,:,3:4];rgb=rgba[:,:,:3]*alpha+(1-alpha)
 lum=rgb[:,:,0]*.2126+rgb[:,:,1]*.7152+rgb[:,:,2]*.0722
 dx=np.abs(np.diff(lum,axis=1));dy=np.abs(np.diff(lum,axis=0));hist=np.histogram(lum,bins=16,range=(0,1))[0]/lum.size
 # Quantized perceptual palette proxy (4x4x4 color bins); no OCR or semantic inference.
 q=np.minimum(3,(rgb*4).astype(int));idx=(q[:,:,0]*16+q[:,:,1]*4+q[:,:,2]).ravel();palette=np.bincount(idx,minlength=64)/idx.size
 grid=lum.reshape(4,48,4,48).mean(axis=(1,3));std=lum.reshape(4,48,4,48).std(axis=(1,3))
 edge=[float(dx.mean()),float(dy.mean()),float((dx>.08).mean()),float((dy>.08).mean())]
 vec=np.concatenate([rgb.mean(axis=(0,1)),rgb.std(axis=(0,1)),np.array([float(alpha.mean()),math.log(im.width/im.height)]),hist,palette,grid.ravel(),std.ravel(),edge])
 return vec.tolist(),{"luminance_p05_p50_p95":[round(float(v),6) for v in np.quantile(lum,[.05,.5,.95])],"alpha_mean":round(float(alpha.mean()),6),"edge_density_horizontal":round(edge[2],6),"edge_density_vertical":round(edge[3],6),"palette_top_bins":[int(v) for v in np.argsort(-palette)[:5]]}
def read_source(path):
 raw=Path(path).read_bytes()
 if sha(raw)!=EXPECTED:raise ValueError("archive_pin")
 out=[]
 with zipfile.ZipFile(io.BytesIO(raw)) as z:
  if z.testzip():raise ValueError("zip_crc")
  m=json.loads(z.read("manifest.json"))
  if m["schema"]!="cromaveu-curated-designs/v1" or m["commit"]!=COMMIT or m["source_repo"]!="douglascorreacavasso/DOCUMENTA-O-BASE" or len(m["entries"])!=17:raise ValueError("manifest")
  for e in m["entries"]:
   if e["source_license"]!="owner-authorized internal use only; no public redistribution" or e["approval_status"]!="pixel-reviewed/private-layout-reference" or e["captured_actual"] is not False or e["kind"] not in ("prototype","icon"):raise ValueError("scope")
   b=z.read("assets/"+e["local_file"])
   if len(b)!=e["bytes"] or sha(b)!=e["content_sha256"] or hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()!=e["git_blob_sha"]:raise ValueError("source_pin")
   with Image.open(io.BytesIO(b)) as im:
    if im.format!="PNG" or list(im.size)!=e["dimensions"]:raise ValueError("image_shape")
    vec,desc=descriptor(im)
   # Preserve source provenance only in private model. Do not include images or unconfirmed labels.
   out.append({"id":e["local_file"],"family":e["project"],"kind":e["kind"],"source_sha256":e["content_sha256"],"git_blob_sha":e["git_blob_sha"],"dimensions":e["dimensions"],"vector":vec,"descriptive":desc})
 return out
def normalize(train,query=None):
 x=np.array([r["vector"] for r in train]);mu=x.mean(0);scale=np.maximum(x.std(0),.025);z=(x-mu)/scale
 return z,mu,scale
def distances(a,b):return np.linalg.norm(a[:,None,:]-b[None,:,:],axis=2)
def fit(train,k=3):
 if len(train)<6:raise ValueError("insufficient")
 z,mu,scale=normalize(train);seeds=[0]
 while len(seeds)<k:
  near=distances(z,z[seeds]).min(1);near[seeds]=-1;seeds.append(int(np.argmax(near)))
 c=z[seeds].copy()
 for _ in range(100):
  lab=np.argmin(distances(z,c),axis=1);new=np.array([z[lab==j].mean(0) if np.any(lab==j) else c[j] for j in range(k)])
  if abs(new-c).max()<1e-9:c=new;break
  c=new
 lab=np.argmin(distances(z,c),axis=1);d=distances(z,z);np.fill_diagonal(d,np.inf)
 return z,mu,scale,c,lab,max(.5,float(np.quantile(d.min(1),.95))*2.5)
def retrieve(train,q):
 z,mu,scale,c,lab,threshold=fit(train);v=(np.array(q["vector"])-mu)/scale;d=np.linalg.norm(z-v,axis=1);cl=int(np.argmin(np.linalg.norm(c-v,axis=1)))
 if d.min()>threshold:return {"covered":False,"baseline":[],"cluster":[],"distance":float(d.min())}
 baseline=sorted(range(len(train)),key=lambda i:(d[i],train[i]["id"]))[:3]
 group=[i for i in range(len(train)) if lab[i]==cl];group=group if len(group)>=3 else list(range(len(train)));cluster=sorted(group,key=lambda i:(d[i],train[i]["id"]))[:3]
 return {"covered":True,"baseline":[train[i]["id"] for i in baseline],"cluster":[train[i]["id"] for i in cluster],"distance":float(d.min())}
def main():
 here=Path(__file__).resolve().parent;path=here/"CROMAVEU-amostra-curada-v1.zip";t=time.perf_counter();rows=read_source(path);ms=(time.perf_counter()-t)*1000
 screens=[r for r in rows if r["kind"]=="prototype"];icons=[r for r in rows if r["kind"]=="icon"];folds=[]
 for q in screens:
  train=[r for r in screens if r["family"]!=q["family"]];assert q["source_sha256"] not in {r["source_sha256"] for r in train}
  folds.append(retrieve(train,q))
 model={"schema":"cromaveu.private-raster-descriptors/1","source_commit":COMMIT,"source_archive_sha256":EXPECTED,"records":rows,"limitations":"private prototypes/icons not live screenshots; pixel descriptors only; no semantic or typography labels; icons not fit with screens; no quality or WCAG claims"}
 model["artifact_sha256"]=digest(model)
 out=here/("private-raster-model-"+model["artifact_sha256"]+".json")
 with out.open("xb") as f:f.write(canonical(model))
 assert digest({k:v for k,v in json.loads(out.read_bytes()).items() if k!="artifact_sha256"})==model["artifact_sha256"]
 covered=sum(r["covered"] for r in folds);same=sum(r["covered"] and r["baseline"][0]==r["cluster"][0] for r in folds)
 report={"schema":"cromaveu.private-raster-evaluation/1","source_archive_sha256":EXPECTED,"verified_records":len(rows),"prototypes":len(screens),"icons_separate":len(icons),"source_commit":COMMIT,"descriptor_length":len(rows[0]["vector"]),"extract_ms":round(ms,3),"holdout":"leave-one-project-out; 12 prototype folds, no labels or approval targets","folds":len(folds),"covered":covered,"cluster_baseline_same_top1":same,"top1_accuracy":None,"gain":None,"reason":"no confirmed similarity labels; only one prototype per family; insufficient for validated generalization","model_sha256":model["artifact_sha256"],"baseline_default":True,"private_only":True}
 (here/"curated-descriptor-report.json").write_text(json.dumps(report,indent=2))
 print(json.dumps(report))
if __name__=="__main__":main()

