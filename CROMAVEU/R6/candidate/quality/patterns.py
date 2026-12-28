"""Q2: deterministic label-free screen-pattern retrieval, no LLM."""
import math,json,os,sqlite3
from pathlib import Path
import numpy as np
from quality_lab import canonical,digest,screen_check,contrast,rgb,token
VERSION="cv.patterns.kmeans/1"
ROLES=("body","heading","button","control","graphic","decor")
FEATURES=("r","g","b","r_std","g_std","b_std","contrast_avg","contrast_min","aspect","density","font_avg","font_std","bold_fraction","asset_ratio","motion_ratio","near_distance","horizontal_alignment","vertical_alignment","overlap")+tuple("role_"+r for r in ROLES)
def vector(s):
 screen_check(s)
 w,h=s["viewport"];cs=s["components"];n=len(cs)
 colors=np.array([rgb(c[k]) for c in cs for k in ("fg","bg")]);cont=[contrast(c["fg"],c["bg"]) for c in cs if c["role"]!="decor" and c["solid_background"]] or [1]
 boxes=np.array([c["box"] for c in cs])/np.array([w,h,w,h]);center=boxes[:,:2]+boxes[:,2:]/2
 nn=ha=va=ov=0.
 if n>1:
  d=np.linalg.norm(center[:,None,:]-center[None,:,:],axis=2);np.fill_diagonal(d,np.inf);nn=d.min(1).mean()
  p=np.triu_indices(n,1);ha=(abs(center[:,None,1]-center[None,:,1])[p]<.025).mean();va=(abs(center[:,None,0]-center[None,:,0])[p]<.025).mean()
  low=np.maximum(boxes[:,None,:2],boxes[None,:,:2]);high=np.minimum((boxes[:,:2]+boxes[:,2:])[:,None,:],(boxes[:,:2]+boxes[:,2:])[None,:,:]);ov=(np.maximum(high-low,0).prod(2)[p]>0).mean()
 fonts=np.array([c["font_px"] for c in cs])
 return np.array([*colors.mean(0),*colors.std(0),np.mean(cont)/21,min(cont)/21,math.log(w/h),min(5,(boxes[:,2]*boxes[:,3]).sum()),fonts.mean()/100,fonts.std()/100,sum(c["bold"] for c in cs)/n,len(s["assets"])/n,len(s["motion"])/n,nn,ha,va,ov]+[sum(c["role"]==r for c in cs)/n for r in ROLES],dtype=float)
def dist(a,b):return np.linalg.norm(a[:,None,:]-b[None,:,:],axis=2)
def trusted(r):
 if set(r)!={"id","source_kind","source_sha256","authorized","screen"} or not token(r["id"]) or r["authorized"] is not True or r["source_kind"] not in ("synthetic_generated","user_authorized_screen") or r["source_sha256"]!=digest(r["screen"]):raise ValueError("source_not_authorized_or_pin")
 return vector(r["screen"])
def validate(model):
 if model.get("version")!=VERSION or model.get("features")!=list(FEATURES) or digest({k:v for k,v in model.items() if k!="artifact_sha256"})!=model.get("artifact_sha256"):raise ValueError("model_integrity")
def fit(records,k=3):
 if not isinstance(records,list) or not 6<=len(records)<=1000 or type(k) is not int or not 2<=k<=min(16,len(records)//2):raise ValueError("training_bounds")
 order=sorted(records,key=lambda r:r["id"])
 if len({r["id"] for r in order})!=len(order) or len({r["source_sha256"] for r in order})!=len(order):raise ValueError("duplicate_source")
 x=np.stack([trusted(r) for r in order]);mean=x.mean(0);scale=np.maximum(x.std(0),.025);z=(x-mean)/scale
 seeds=[0]
 while len(seeds)<k:
  d=dist(z,z[seeds]).min(1);d[seeds]=-1;seeds.append(int(np.argmax(d)))
 c=z[seeds].copy()
 for _ in range(100):
  labels=np.argmin(dist(z,c),axis=1);new=np.array([z[labels==j].mean(0) if np.any(labels==j) else c[j] for j in range(k)])
  if abs(new-c).max()<1e-9:c=new;break
  c=new
 labels=np.argmin(dist(z,c),axis=1)
 if len(set(labels.tolist()))!=k:raise ValueError("degenerate_clusters")
 d=dist(z,z);np.fill_diagonal(d,np.inf);threshold=max(.45,float(np.quantile(d.min(1),.95))*2.5)
 body={"version":VERSION,"features":list(FEATURES),"algorithm":"deterministic_farthest_seed_kmeans","mean":mean.tolist(),"scale":scale.tolist(),"centers":c.tolist(),"vectors":z.tolist(),"cluster":labels.tolist(),"threshold":threshold,"sources":[{key:r[key] for key in ("id","source_kind","source_sha256")} for r in order],"label_free":True}
 return {**body,"artifact_sha256":digest(body)}
def save_model(model,directory):
 validate(model);p=Path(directory)/("pattern-model-"+model["artifact_sha256"]+".json")
 if p.exists():
  if p.read_bytes()!=canonical(model):raise ValueError("model_collision")
  return p
 with p.open("xb") as f:f.write(canonical(model));f.flush();os.fsync(f.fileno())
 return p
def load_model(path,expected):
 p=Path(path)
 if p.stat().st_size>64*1024*1024:raise ValueError("model_size")
 obj=json.loads(p.read_bytes());validate(obj)
 if obj["artifact_sha256"]!=expected:raise ValueError("unexpected_revision")
 return obj
class Feedback:
 def __init__(self,path):
  self.db=sqlite3.connect(path);self.db.execute("CREATE TABLE IF NOT EXISTS pattern_feedback_v1(event_id TEXT PRIMARY KEY,project TEXT,query_sha TEXT,model_sha TEXT,design_id TEXT,accepted INTEGER,UNIQUE(project,query_sha,model_sha,design_id))");self.db.commit()
 def close(self):self.db.close()
 def record(self,event_id,project,query,result,design_id,accepted):
  if not token(event_id) or not token(project) or type(accepted) is not bool or result.get("status")!="candidate" or result.get("query_sha256")!=digest(query) or result.get("project")!=project or digest({k:v for k,v in result.items() if k!="receipt_sha256"})!=result.get("receipt_sha256") or design_id not in [x["id"] for x in result["matches"]]:raise ValueError("feedback_requires_candidate")
  row=(event_id,project,result["query_sha256"],result["model_sha256"],design_id,int(accepted))
  with self.db:
   old=self.db.execute("SELECT project,query_sha,model_sha,design_id,accepted FROM pattern_feedback_v1 WHERE event_id=?",(event_id,)).fetchone()
   if old:return old==row[1:]
   prior=self.db.execute("SELECT accepted FROM pattern_feedback_v1 WHERE project=? AND query_sha=? AND model_sha=? AND design_id=?",row[1:5]).fetchone()
   if prior:return prior[0]==row[-1]
   self.db.execute("INSERT INTO pattern_feedback_v1 VALUES (?,?,?,?,?,?)",row)
  return True
 def stats(self,project,model):
  return {d:(n,a) for d,n,a in self.db.execute("SELECT design_id,COUNT(*),SUM(accepted) FROM pattern_feedback_v1 WHERE project=? AND model_sha=? GROUP BY design_id",(project,model))}
def retrieve(model,query,topk=5,feedback=None,method="cluster"):
 validate(model)
 if type(topk) is not int or not 1<=topk<=20 or method not in ("cluster","baseline"):raise ValueError("query_options")
 x=(vector(query)-np.array(model["mean"]))/np.array(model["scale"]);z=np.array(model["vectors"]);d=np.linalg.norm(z-x,axis=1);cl=int(np.argmin(np.linalg.norm(np.array(model["centers"])-x,axis=1)))
 base={"schema":"cv.patterns.retrieval/1","model_sha256":model["artifact_sha256"],"query_sha256":digest(query),"project":query["project"],"cluster":cl,"nearest_distance":round(float(d.min()),6),"threshold":round(model["threshold"],6),"method":method,"status":"abstain","reason":"out_of_distribution","matches":[]}
 if float(d.min())<=model["threshold"]:
  pool=list(range(len(z)))
  if method=="cluster":
   group=[i for i in pool if model["cluster"][i]==cl]
   if len(group)>=topk and min(d[i] for i in group)<=model["threshold"]:pool=group
  stats=feedback.stats(query["project"],model["artifact_sha256"]) if feedback else {}
  def score(i):
   n,a=stats.get(model["sources"][i]["id"],(0,0));bonus=(2*a-n)/(n+4)*.35 if n else 0.
   return float(d[i])-bonus
  ranked=sorted(pool,key=lambda i:(score(i),model["sources"][i]["id"]))[:topk]
  base.update(status="candidate",reason="nearest_authorized_patterns",matches=[{**model["sources"][i],"distance":round(float(d[i]),6),"rank_score":round(score(i),6),"feedback_count":stats.get(model["sources"][i]["id"],(0,0))[0]} for i in ranked])
 return {**base,"receipt_sha256":digest(base)}

