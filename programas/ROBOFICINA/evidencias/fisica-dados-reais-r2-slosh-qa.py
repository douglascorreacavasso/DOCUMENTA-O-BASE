import urllib.request,hashlib,zipfile,io,collections,json,re
import numpy as np
u='https://zenodo.org/records/16309247/files/Dataset_Time_Optimal_Trajectory_Planning_for_Anti_Sloshing_Robotic_Manipulation_of_Multiple_Liquid_Filled_Containers.zip?download=1'
with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Public research dataset validation'}),timeout=45) as r:b=r.read(1_000_001)
assert len(b)==128430 and hashlib.md5(b).hexdigest()=='b7dcf0b7de4ae857d7d4dbb672503d2b' and hashlib.sha256(b).hexdigest()=='96d87aa21eac163f778cd3632151598540abfa111e64aa40c8ce60efb78ea8b0'
z=zipfile.ZipFile(io.BytesIO(b)); groups=collections.defaultdict(dict); rows=[]; files=[i for i in z.infolist() if not i.is_dir()];assert len(files)==38 and sum(i.file_size for i in files)<1_000_000
for i in files:
 m=re.fullmatch(r'Dataset/CSV_files/([12][AB])_(nonoptimized|optimized)_SH_(exp|model)_(IC|EC)\.csv',i.filename)
 if not m:continue
 tr,law,typ,container=m.groups();raw=z.read(i);assert raw.splitlines()[0].strip()==b't,SH'
 a=np.loadtxt(io.BytesIO(raw),delimiter=',',skiprows=1,ndmin=2)
 assert a.shape[1]==2 and len(a)>1 and np.isfinite(a).all() and np.all(np.diff(a[:,0])>0)
 key=(tr,law,container);assert typ not in groups[key];groups[key][typ]=a
assert len(groups)==12 and all(set(x)=={'exp','model'} for x in groups.values())
for key,parts in sorted(groups.items()):
 e,m=parts['exp'],parts['model']; ok=(e[:,0]>=m[0,0])&(e[:,0]<=m[-1,0]);assert np.count_nonzero(ok)>0
 er=e[ok,1]-np.interp(e[ok,0],m[:,0],m[:,1]);rows.append((key,er,len(e),len(m),float(e[ok,0].min()),float(e[ok,0].max())))
# Group-level holdout before any fitting: trajectory family 2B is never used in fit.
train=[r for r in rows if r[0][0]!='2B'];hold=[r for r in rows if r[0][0]=='2B'];assert len(train)==10 and len(hold)==2
offset=float(np.mean([e.mean() for _,e,*_ in train]))
def evaluate(seq,k):
 errs=[e-k for _,e,*_ in seq]
 return {'series':len(seq),'samples_matched':sum(len(e) for e in errs),'mean_bias_mm':float(np.mean([e.mean() for e in errs])),'mean_mae_mm':float(np.mean([np.mean(abs(e)) for e in errs])),'equal_series_rmse_mm':float(np.sqrt(np.mean([np.mean(e**2) for e in errs]))),'max_abs_mm':float(max(np.max(abs(e)) for e in errs))}
out={'source_url':u,'archive_sha256':hashlib.sha256(b).hexdigest(),'archive_bytes':len(b),'license':'CC-BY-4.0','version':'v1 2025-07-22; superseded v6 not downloaded due 18.4 GB size','series_pairs':len(rows),'csv_parsed':24,'files_ignored':len(files)-24,'method':'timestamp overlap; linear interpolation of supplied model to experimental timestamps; no extrapolation; no trajectory/model optimization','fit_method':'constant residual only statistical diagnostic, fit on ten series from 1A,1B,2A; holdout 2B entire family','offset_fit_mm':offset,'training_baseline':evaluate(train,0),'training_corrected':evaluate(train,offset),'holdout_baseline':evaluate(hold,0),'holdout_corrected':evaluate(hold,offset),'individual':[{ 'group':list(key),'experimental_samples':nexp,'model_samples':nmod,'overlap_samples':len(e),'overlap_s':[lo,hi],'baseline':evaluate([row],0),'diagnostic_offset':evaluate([row],offset)} for row in rows for key,e,nexp,nmod,lo,hi in [row]],'scope':'container liquid height only; author-provided physical experiment/model, no independent validation; no robot accuracy claim','hardware':False,'transferred':False,'executed_third_party_code':False}
print(json.dumps(out,separators=(',',':'),allow_nan=False))
