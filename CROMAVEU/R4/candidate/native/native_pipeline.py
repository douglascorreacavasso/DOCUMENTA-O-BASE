"""CROMAVÉU native perception Q3: owner-authorized image -> pinned engines -> Q2 descriptors.
Read-only source; no recomposition, camera, network, models, depth or automatic training.
"""
import argparse,hashlib,io,json,math,os,shutil,sqlite3,sys,time
from pathlib import Path
import numpy as np
from PIL import Image
from q2_pixel_descriptor import descriptor
HERE=Path(__file__).resolve().parent
VENDOR=HERE/"vendor"
sys.path.insert(0,str(VENDOR))
def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def verify_pins():
 p=json.loads((HERE/"pins.json").read_text())
 for e in p:
  b=(VENDOR/e["vendor"]).read_bytes()
  if hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()!=e["git_blob_sha"]:raise ValueError("native_source_pin")
 return p
def status(engine,state,**fields):return {"engine":engine,"state":state,**fields}
def rect(b,w,h):
 x0,y0,x1,y1=map(float,b)
 if not 0<=x0<x1<=w or not 0<=y0<y1<=h:raise ValueError("bbox_outside_source")
 return {"x":x0/w,"y":y0/h,"w":(x1-x0)/w,"h":(y1-y0)/h}
def color(rgb):
 return "#"+"".join(f"{int(v):02x}" for v in np.median(rgb.reshape(-1,3),axis=0))
def run(path,expected_sha,authorized=False,roi=None,language="eng"):
 if authorized is not True:raise ValueError("explicit_authorized_source_required")
 p=Path(path)
 with p.open("rb") as f:raw=f.read(32*1024*1024+1)
 if len(raw)>32*1024*1024 or hashlib.sha256(raw).hexdigest()!=expected_sha:raise ValueError("source_pin_or_size")
 pins=verify_pins()
 with Image.open(io.BytesIO(raw)) as im:
  if im.format not in ("PNG","JPEG","WEBP") or getattr(im,"n_frames",1)!=1 or im.width*im.height>1048576 or min(im.size)<16:raise ValueError("bounded_single_image")
  # Reject non-opaque source rather than assuming background colors.
  if "A" in im.mode and im.getchannel("A").getextrema()!=(255,255):raise ValueError("transparent_source_requires_review")
  image=im.convert("RGB")
 a=np.array(image);h,w=a.shape[:2];regions=[];stages=[];words=[]
 vec,desc=descriptor(image)
 # Palette from actual visible pixels, quantized for a bounded receipt.
 pal_image=image.resize((128,128),Image.Resampling.BILINEAR).quantize(colors=8)
 pal=pal_image.getpalette();counts=sorted(pal_image.getcolors(),reverse=True)
 palette=[{"color":"#"+"".join(f"{v:02x}" for v in pal[3*i:3*i+3]),"fraction":n/(128*128)} for n,i in counts]
 try:
  import cv2
  cv2.setNumThreads(1);cv2.setRNGSeed(1)
  from iris import core
  t=time.perf_counter();found=core.automatic(a,min_area=64,max_regions=24)
  for r in found:
   m=r.metadata()
   if m["visible"]:
    regions.append({"source":"IRIS",**rect(m["bbox_xyxy"],w,h),"color":color(a[r.mask]),"area_px":m["area"],"interpretation":"luminance_component_review_required"})
  stages.append(status("IRIS","native_executed",regions=len(found),ms=round((time.perf_counter()-t)*1000,3),scope="nonsemantic Otsu components"))
 except ImportError:stages.append(status("IRIS","skipped_dependency",reason="opencv_unavailable"))
 except Exception:stages.append(status("IRIS","abstain",reason="native_segmentation_not_confirmed"))
 if roi is not None:
  if len(roi)!=4 or any(type(v) is not int for v in roi):raise ValueError("roi")
  x,y,rw,rh=roi;rect((x,y,x+rw,y+rh),w,h)
  try:
   import cv2
   from ota.material_appearance import inspect
   t=time.perf_counter();metrics,mask=inspect(a,roi,sphere=False)
   if not np.isfinite(np.asarray(metrics["detail_bands"])).all():raise ValueError("metrics")
   ys,xs=np.where(mask);bbox=(int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1))
   regions.append({"source":"OTA",**rect(bbox,w,h),"color":color(a[mask]),"area_px":int(mask.sum()),"interpretation":"visible_appearance_roi_review_required"})
   stages.append(status("OTA","native_executed",metrics=metrics,mask_sha256=hashlib.sha256(mask.astype(np.uint8).tobytes()).hexdigest(),ms=round((time.perf_counter()-t)*1000,3),scope="appearance only, no physical material or depth"))
  except ImportError:stages.append(status("OTA","skipped_dependency",reason="opencv_unavailable"))
  except Exception:stages.append(status("OTA","abstain",reason="native_roi_unconfirmed"))
 else:stages.append(status("OTA","abstain",reason="explicit_roi_required"))
 try:
  from votra.motriz_layers import seg_cpu
  scale=min(1.,128/max(w,h));sw=round(w*scale);sh=round(h*scale);
  if min(sw,sh)<16:raise ValueError("unsupported_contour_aspect")
  small=np.array(image.resize((sw,sh),Image.Resampling.LANCZOS))
  t=time.perf_counter();r=seg_cpu.executar({"imagem":small})
  if r.get("estado")=="contorno_candidato":
   contour=[[float(x)/sw,float(y)/sh] for x,y in r["contorno"]]
   if not all(0<=x<=1 and 0<=y<=1 for x,y in contour):raise ValueError("normalized_contour")
   x0,y0,x1,y1=map(int,r["bbox"]);regions.append({"source":"VOTRA","color":color(small[y0:y1,x0:x1]),"color_scope":"bbox_median_not_segmentation_mask",**rect(r["bbox"],sw,sh),"interpretation":"pixel_corner_contour_at_resampled_scale_review_required","contour":contour,"source_pixel_scale":[w/sw,h/sh]})
   stages.append(status("VOTRA","native_executed",resampled_dimensions=[sw,sh],contour_points=len(contour),polygon_state=r["polygon_state"],holes=r["holes_count"],depth_state="not_supplied",ms=round((time.perf_counter()-t)*1000,3),scope="CPU contour only, no background/recomposition"))
  else:stages.append(status("VOTRA","abstain",reason=r.get("estado","native_contour_unconfirmed")))
 except ImportError:stages.append(status("VOTRA","skipped_dependency",reason="numpy_unavailable"))
 except Exception:stages.append(status("VOTRA","abstain",reason="native_contour_unconfirmed"))
 executable=shutil.which("tesseract")
 if not executable and os.name=="nt":
  fixed=Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
  if fixed.is_file():executable=str(fixed)
 if not executable:stages.append(status("OCROTA","skipped_dependency",reason="tesseract_unavailable"))
 elif language not in ("eng","por","por+eng"):raise ValueError("language_scope")
 else:
  try:
   from ocrota.ocr_camadas import recognize,associate
   t=time.perf_counter();raw_words=recognize(image,lang=language,psm=11,executable=executable)
   # Never infer physical foreground/background without explicit evidence.
   words=associate(raw_words,np.full((h,w),127,np.uint8))
   stages.append(status("OCROTA","native_executed",word_count=len(words),layer_unknown=sum(x["layer"]=="unknown" for x in words),language=language,ms=round((time.perf_counter()-t)*1000,3),scope="observed OCR, layer/depth unknown"))
  except ImportError:stages.append(status("OCROTA","skipped_dependency",reason="ocr_dependency_unavailable"))
  except Exception:stages.append(status("OCROTA","abstain",reason="local_ocr_unconfirmed_or_language_unavailable"))
 if hashlib.sha256(p.read_bytes()).hexdigest()!=expected_sha:raise ValueError("source_changed")
 q2={"schema":"cromaveu.q2.raster-reference/1","sourceSha256":expected_sha,"vector":vec,"descriptive":desc,"reviewRequired":True,"automatic_training":False,"kind":"authorized_raster_reference","descriptor_sha256":hashlib.sha256((HERE/"q2_pixel_descriptor.py").read_bytes()).hexdigest()}
 # OCR text stays in local review receipt, it is not stored in reusable Q2 index.
 report={"schema":"cromaveu.perception/v1","sourceSha256":expected_sha,"dimensions":[w,h],"palette":palette,"regions":regions,"engines":stages,"source_pins":pins,"ocr_words":words,"q2_candidate":q2,"reviewRequired":True,"scope":"authorized visible pixels only; no semantic labels, depth, reconstruction or recomposition","source_unchanged":True}
 report["receiptSha256"]=digest(report)
 return report
class ReviewLibrary:
 def __init__(self,path):
  self.db=sqlite3.connect(path);self.db.execute("CREATE TABLE IF NOT EXISTS native_refs_v2 (receipt TEXT PRIMARY KEY,source_sha TEXT UNIQUE,record_json TEXT)");self.db.execute("CREATE TABLE IF NOT EXISTS native_feedback_v2 (event_id TEXT PRIMARY KEY,receipt TEXT UNIQUE,accepted INTEGER)");self.db.commit()
 def close(self):self.db.close()
 def stage(self,r):
  if r.get("schema")!="cromaveu.perception/v1" or not r.get("reviewRequired") or digest({k:v for k,v in r.items() if k!="receiptSha256"})!=r.get("receiptSha256"):raise ValueError("invalid_receipt")
  q=r["q2_candidate"]
  if q.get("sourceSha256")!=r["sourceSha256"] or q.get("reviewRequired") is not True or q.get("automatic_training") is not False or len(q.get("vector",[]))!=124 or not np.isfinite(np.asarray(q["vector"],dtype=float)).all():raise ValueError("invalid_q2_candidate")
  data=canonical(q).decode()
  with self.db:
   old=self.db.execute("SELECT receipt,record_json FROM native_refs_v2 WHERE source_sha=?",(r["sourceSha256"],)).fetchone()
   if old:
    if old[1]!=data:raise ValueError("source_version_conflict_use_separate_ledger")
    return old[0]
   self.db.execute("INSERT INTO native_refs_v2 VALUES (?,?,?)",(r["receiptSha256"],r["sourceSha256"],data))
  return r["receiptSha256"]
 def feedback(self,receipt,event_id,accepted):
  if not isinstance(event_id,str) or not 1<=len(event_id)<=80 or type(accepted) is not bool:raise ValueError("feedback_scope")
  with self.db:
   if not self.db.execute("SELECT 1 FROM native_refs_v2 WHERE receipt=?",(receipt,)).fetchone():raise ValueError("unknown_reference")
   old=self.db.execute("SELECT receipt,accepted FROM native_feedback_v2 WHERE event_id=?",(event_id,)).fetchone()
   if old:return old==(receipt,int(accepted))
   existing=self.db.execute("SELECT accepted FROM native_feedback_v2 WHERE receipt=?",(receipt,)).fetchone()
   if existing:return existing[0]==int(accepted)
   self.db.execute("INSERT INTO native_feedback_v2 VALUES (?,?,?)",(event_id,receipt,int(accepted)))
  return True
 def approved(self):
  return [json.loads(x[0]) for x in self.db.execute("SELECT r.record_json FROM native_refs_v2 r JOIN native_feedback_v2 f USING(receipt) WHERE f.accepted=1")]
def main():
 p=argparse.ArgumentParser();p.add_argument("image",type=Path);p.add_argument("--sha256",required=True);p.add_argument("--authorized",action="store_true");p.add_argument("--roi",nargs=4,type=int);p.add_argument("--lang",default="eng");p.add_argument("--out",type=Path,required=True);p.add_argument("--ledger",type=Path)
 a=p.parse_args();r=run(a.image,a.sha256,a.authorized,a.roi,a.lang)
 with a.out.open("xb") as f:f.write(canonical(r))
 if a.ledger:
  l=ReviewLibrary(a.ledger)
  try:staged=l.stage(r)
  finally:l.close()
 print(json.dumps({"receiptSha256":r["receiptSha256"],"engines":r["engines"],"region_count":len(r["regions"]),"q2_vector_length":len(r["q2_candidate"]["vector"]),"reviewRequired":True},ensure_ascii=False))
if __name__=="__main__":main()

