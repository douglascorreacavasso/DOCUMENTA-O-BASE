"""CROMAVÉU Quality Lab 13: reversible design recipes, not live DOM or AI LLM."""
from __future__ import annotations
import hashlib, json, math, os, re, sqlite3, io, time
from pathlib import Path
LEVELS=("economico","equilibrado","alto","cinematografico")
# Pixel cap, DPR, decorative blur px, shadow layers, animation frame cap, pixel-cost factor.
PROFILE={
 "economico":(512,1,0,0,0,1.0),
 "equilibrado":(1024,1.5,4,1,30,1.15),
 "alto":(2048,2,8,2,60,1.4),
 "cinematografico":(4096,3,16,3,60,1.8),
}
def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def token(x):return isinstance(x,str) and re.fullmatch(r"[a-zA-Z0-9_-]{1,80}",x) is not None
def num(x,lo,hi):
 if type(x) not in (int,float) or not math.isfinite(x) or not lo<=x<=hi:raise ValueError("invalid_numeric")
 return x
def rgb(x):
 if not isinstance(x,str) or not re.fullmatch(r"#[0-9a-fA-F]{6}",x):raise ValueError("solid_color_required")
 return tuple(int(x[i:i+2],16)/255 for i in (1,3,5))
def contrast(a,b):
 def lum(c):return sum(k*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x,k in zip(rgb(c),(.2126,.7152,.0722)))
 a,b=sorted((lum(a),lum(b)))
 return (b+.05)/(a+.05)
def screen_check(s):
 if not isinstance(s,dict) or set(s)!={"project","viewport","components","assets","motion","brand"} or not token(s["project"]):raise ValueError("screen_schema")
 w,h=s["viewport"];num(w,1,8192);num(h,1,8192)
 if not isinstance(s["components"],list) or not 1<=len(s["components"])<=512 or not isinstance(s["assets"],list) or len(s["assets"])>512 or not isinstance(s["motion"],list) or len(s["motion"])>128 or not isinstance(s["brand"],list) or len(s["brand"])>32:raise ValueError("screen_bounds")
 for color in s["brand"]:rgb(color)
 ids=set();issues=[]
 for c in s["components"]:
  if set(c)!={"id","role","box","fg","bg","font_px","bold","solid_background","text","focus_visible"} or not token(c["id"]) or c["id"] in ids or c["role"] not in ("body","heading","button","control","graphic","decor") or not isinstance(c["text"],str) or len(c["text"])>4000 or any(type(c[k]) is not bool for k in ("bold","solid_background","focus_visible")):raise ValueError("component_schema")
  ids.add(c["id"]);x,y,cw,ch=c["box"];num(x,0,8192);num(y,0,8192);num(cw,1,8192);num(ch,1,8192);num(c["font_px"],0,300);rgb(c["fg"]);rgb(c["bg"])
  if c["role"]=="decor":continue
  threshold=3 if (c["role"]=="graphic" or c["font_px"]>=24 or c["font_px"]>=18.6667 and c["bold"]) else 4.5
  if c["role"]=="control" and not c["text"]:threshold=3
  if not c["solid_background"]:issues.append((c["id"],"unverified_background"))
  elif contrast(c["fg"],c["bg"])+1e-9<threshold:issues.append((c["id"],"contrast_below_threshold"))
  if c["role"] in ("control","button") and not c["focus_visible"]:issues.append((c["id"],"focus_unverified"))
 for a in s["assets"]:
  if set(a)!={"id","w","h","css_w","css_h","locked","decorative","sha256"} or not token(a["id"]) or a["id"] in ids or type(a["locked"]) is not bool or type(a["decorative"]) is not bool or not re.fullmatch(r"[a-f0-9]{64}",a["sha256"]):raise ValueError("asset_schema")
  ids.add(a["id"])
  for k in ("w","h","css_w","css_h"):num(a[k],1,8192)
  if type(a["w"]) is not int or type(a["h"]) is not int:raise ValueError("asset_pixels")
 for m in s["motion"]:
  if set(m)!={"id","kind","essential","static_alternative","duration_ms"} or not token(m["id"]) or m["id"] in ids or m["kind"] not in ("transform","opacity","layout","filter") or type(m["essential"]) is not bool or type(m["static_alternative"]) is not bool:raise ValueError("motion_schema")
  ids.add(m["id"]);num(m["duration_ms"],1,60000)
 return issues
def extract(screen):
 screen_check(screen)
 w,h=screen["viewport"];c=screen["components"];a=screen["assets"]
 counts={r:sum(x["role"]==r for x in c) for r in ("body","heading","button","control","graphic","decor")}
 # Feature keys normalize layout density and role counts; no text or user colors in history.
 palette={}
 for x in c:
  for k in ("fg","bg"):
   col=x[k].lower();palette[col]=palette.get(col,0)+1
 sizes={}
 for x in c:
  shape=(round(x["box"][2]/max(w,1),2),round(x["box"][3]/max(h,1),2))
  key=f"{shape[0]:.2f}x{shape[1]:.2f}";sizes[key]=sizes.get(key,0)+1
 return {"role_counts":counts,"density_bucket":min(10,int(10*sum(x["box"][2]*x["box"][3] for x in c)/(w*h))),"aspect_bucket":round(w/h,1),"asset_count":len(a),"motion_count":len(screen["motion"]),"font_median":sorted(x["font_px"] for x in c)[len(c)//2],"palette_counts":dict(sorted(palette.items())),"repeated_normalized_sizes":dict(sorted(sizes.items()))}
def hardware_check(h):
 if set(h)!={"max_asset_px","rgba_budget_mib","composite_budget_mpix","reduced_motion","gpu_verified"} or type(h["reduced_motion"]) is not bool or type(h["gpu_verified"]) is not bool:raise ValueError("hardware_schema")
 num(h["max_asset_px"],128,8192);num(h["rgba_budget_mib"],1,65536);num(h["composite_budget_mpix"],.01,10000)
def profile(screen,h,level):
 cap,dpr,blur,shadow,fps,factor=PROFILE[level];cap=min(cap,h["max_asset_px"])
 assets=[];bytes_used=0;violations=[]
 for a in screen["assets"]:
  # Critical art, logo and text-bearing assets are never transformed; budget may demand abstention.
  if a["locked"] or not a["decorative"]:scale=1
  else:scale=min(1,cap/max(a["w"],a["h"]),a["css_w"]*dpr/a["w"],a["css_h"]*dpr/a["h"])
  tw=max(1,round(a["w"]*scale));th=max(1,round(a["h"]*scale))
  if max(tw,th)>h["max_asset_px"]:violations.append("asset_hardware_limit")
  bytes_used+=tw*th*4
  assets.append({"id":a["id"],"width":tw,"height":th,"source_sha256":a["sha256"],"convert":(tw,th)!=(a["w"],a["h"]),"locked":a["locked"] or not a["decorative"]})
 motions=[]
 for m in screen["motion"]:
  if h["reduced_motion"] or fps==0:
   if m["essential"] and not m["static_alternative"]:violations.append("essential_motion_no_static_alternative")
   action="static_alternative" if m["essential"] else "disable_decorative"
  elif m["kind"] in ("layout","filter"):
   action="review_transform_or_opacity" # never rewrite layout or functional animation automatically
   if m["essential"]:violations.append("essential_animation_unverified")
  else:action="retain_compositor_property"
  motions.append({"id":m["id"],"action":action,"fps_max":0 if action in ("disable_decorative","static_alternative") else fps})
 w,hh=screen["viewport"];estimated=round(w*hh*dpr*dpr*factor/1e6,5);mib=bytes_used/1048576
 if mib>h["rgba_budget_mib"]:violations.append("rgba_budget")
 if estimated>h["composite_budget_mpix"]:violations.append("composite_budget")
 return {"level":level,"assets":assets,"motion":motions,"estimated_rgba_mib":round(mib,5),"estimated_composite_mpix":estimated,"fit":not violations,"violations":sorted(set(violations)),"css_vars":{"--cv-decor-blur":f"{blur}px","--cv-decor-shadow-layers":str(shadow),"--cv-decor-motion-fps":str(0 if h["reduced_motion"] else fps),"--cv-decor-occlusion":"static-layer" if shadow else "none"}}
class Ledger:
 """Append-only explicit decisions; separate SQLite file; no import/reset/destructive migration."""
 def __init__(self,path):
  self.db=sqlite3.connect(path)
  self.db.execute("CREATE TABLE IF NOT EXISTS quality_feedback_v1 (event_id TEXT PRIMARY KEY, project TEXT NOT NULL, context TEXT NOT NULL, level TEXT NOT NULL, plan_sha TEXT NOT NULL, accepted INTEGER NOT NULL, receipt TEXT NOT NULL)")
  self.db.commit()
 def close(self):self.db.close()
 def feedback(self,event_id,plan,accepted):
  if not token(event_id) or type(accepted) is not bool or plan.get("status")!="candidate" or digest({k:v for k,v in plan.items() if k!="receipt_sha256"})!=plan.get("receipt_sha256"):raise ValueError("feedback_requires_candidate")
  row=(event_id,plan["project"],plan["context"],plan["chosen"]["level"],plan["receipt_sha256"],int(accepted))
  receipt=digest(row)
  with self.db:
   current=self.db.execute("SELECT project,context,level,plan_sha,accepted,receipt FROM quality_feedback_v1 WHERE event_id=?",(event_id,)).fetchone()
   if current:return current==row[1:]+(receipt,)
   previous=self.db.execute("SELECT accepted FROM quality_feedback_v1 WHERE project=? AND plan_sha=?",(plan["project"],plan["receipt_sha256"])).fetchone()
   if previous:return previous[0]==int(accepted)
   self.db.execute("INSERT INTO quality_feedback_v1 VALUES (?,?,?,?,?,?,?)",row+(receipt,))
  return True
 def stats(self,project,context):
  return {level:(count,accepted) for level,count,accepted in self.db.execute("SELECT level,COUNT(*),SUM(accepted) FROM quality_feedback_v1 WHERE project=? AND context=? GROUP BY level",(project,context))}
def plan(screen,hardware,preference,history=None):
 issues=screen_check(screen);hardware_check(hardware)
 if preference not in LEVELS+("auto",):raise ValueError("preference")
 context=digest({"features":extract(screen),"hardware":hardware})
 stats=history.stats(screen["project"],context) if history else {}
 maxidx=LEVELS.index(preference) if preference!="auto" else 3
 options=[profile(screen,hardware,l) for l in LEVELS[:maxidx+1]]
 eligible=[o for o in options if o["fit"]]
 selected=eligible[-1] if eligible else None
 reasons=["declared_budget_estimate_not_measured","original_semantics_and_brand_locked"]
 if preference=="auto" and selected is not None:
  # Explicit feedback can demote rejected profiles, never override a manual selection or budget.
  eligible=[o for o in eligible if not (stats.get(o["level"],(0,0))[0]>=3 and stats[o["level"]][1]/stats[o["level"]][0]<.5)]
  selected=eligible[-1] if eligible else None
  if selected and selected!=options[-1]:reasons.append("budget_or_explicit_feedback_lower_level")
 if not hardware["gpu_verified"]:reasons.append("gpu_unverified_cpu_only")
 if issues:reasons.append("accessibility_review_required")
 if not selected:reasons.append("no_budget_safe_profile")
 out={"schema":"cromaveu.quality.plan/1","project":screen["project"],"context":context,"screen_sha256":digest(screen),"preference":preference,"status":"candidate" if selected and not issues else "abstain","chosen":selected if not issues else None,"options":options,"accessibility_issues":issues,"feedback_counts":stats,"reasons":reasons,"apply_automatically":False}
 return {**out,"receipt_sha256":digest(out)}
def compare(original,copy):
 # JANUS-style exact identity gate, not perceptual screenshot proof.
 screen_check(original);screen_check(copy)
 a={x["id"]:x for x in original["components"]};b={x["id"]:x for x in copy["components"]}
 differences=[]
 for i in sorted(set(a)|set(b)):
  if i not in a or i not in b:differences.append((i,"missing_or_added"));continue
  for k in ("role","box","text","fg","bg","font_px","bold","solid_background","focus_visible"):
   if a[i][k]!=b[i][k]:differences.append((i,k))
 if original["brand"]!=copy["brand"]:differences.append(("brand","palette"))
 if original["viewport"]!=copy["viewport"]:differences.append(("viewport","geometry"))
 ax={x["id"]:x for x in original["assets"] if x["locked"] or not x["decorative"]};bx={x["id"]:x for x in copy["assets"] if x["locked"] or not x["decorative"]}
 if ax!=bx:differences.append(("locked_assets","identity"))
 mx={x["id"]:x for x in original["motion"] if x["essential"]};my={x["id"]:x for x in copy["motion"] if x["essential"]}
 if mx!=my:differences.append(("essential_motion","identity"))
 return {"equivalent":not differences,"differences":differences}
def convert_asset(source,target,expected_sha256,width,height):
 """Explicit candidate copy of one decorative raster; no in-place write or upscaling."""
 from PIL import Image
 source,target=Path(source),Path(target)
 if source.resolve()==target.resolve():raise ValueError("source_overwrite")
 if type(width) is not int or type(height) is not int:raise ValueError("pixel_type")
 num(width,1,8192);num(height,1,8192)
 with source.open("rb") as f:raw=f.read(32*1024*1024+1)
 if len(raw)>32*1024*1024 or hashlib.sha256(raw).hexdigest()!=expected_sha256:raise ValueError("source_pin_or_size")
 with Image.open(io.BytesIO(raw)) as im:
  sw,sh=im.size
  if sw*sh>16777216 or im.format not in ("PNG","JPEG","WEBP") or getattr(im,"n_frames",1)!=1 or width>sw or height>sh:raise ValueError("unsupported_or_upscale")
  if abs(width/sw-height/sh)>max(1/sw,1/sh):raise ValueError("aspect_ratio")
  if im.info.get("icc_profile"):raise ValueError("color_profile_requires_review")
  im=im.convert("RGBA");im.thumbnail((width,height),Image.Resampling.LANCZOS)
  buf=io.BytesIO();im.save(buf,format="PNG");data=buf.getvalue();dims=im.size
 with target.open("xb") as f:f.write(data)
 return {"source_sha256":expected_sha256,"output_sha256":hashlib.sha256(data).hexdigest(),"width":dims[0],"height":dims[1],"original_unchanged":hashlib.sha256(source.read_bytes()).hexdigest()==expected_sha256}

def convert_planned_asset(recipe,asset_id,source,target):
 if recipe.get("status")!="candidate" or digest({k:v for k,v in recipe.items() if k!="receipt_sha256"})!=recipe.get("receipt_sha256"):raise ValueError("plan_integrity")
 rows=[a for a in recipe["chosen"]["assets"] if a["id"]==asset_id]
 if len(rows)!=1 or rows[0]["locked"] or not rows[0]["convert"]:raise ValueError("asset_not_authorized_for_conversion")
 a=rows[0]
 return convert_asset(source,target,a["source_sha256"],a["width"],a["height"])

