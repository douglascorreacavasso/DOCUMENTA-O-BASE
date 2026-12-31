import urllib.request,hashlib,zipfile,io,collections,json,sys,re
import numpy as np
u='https://zenodo.org/records/6364950/files/insertion-dataset.zip?download=1'
with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Public research dataset validation'}),timeout=90) as r:b=r.read(20_000_001)
assert len(b)==12140514 and hashlib.md5(b).hexdigest()=='61029a290d4512382cd6a11e53def18a' and hashlib.sha256(b).hexdigest()=='15e5af2cba6ee3fd559ab7c9c66884e3105e59b7dde49c3430df2ae8327b625c'
groups=collections.defaultdict(dict); z=zipfile.ZipFile(io.BytesIO(b)); allf=[i for i in z.infolist() if not i.is_dir()]
assert len(allf)==1500 and sum(i.file_size for i in allf)<50_000_000
for i in allf:
 if not i.filename.endswith('.csv'):continue
 parts=i.filename.split('/');assert len(parts)==4 and parts[1] in ('1','2','3','4')
 n=parts[-1]; typ=next(x for x in ('ft_tool','x_ref','ft','x') if n.startswith(x+'_'))
 key=(parts[1],parts[2],n[len(typ)+1:-4]); assert typ not in groups[key]
 a=np.loadtxt(io.BytesIO(z.read(i)),delimiter=',',dtype=float,ndmin=2)
 assert a.shape[1]==(7 if typ in ('x','x_ref') else 6) and np.isfinite(a).all()
 groups[key][typ]=a
assert len(groups)==300 and all(set(v)=={'x','x_ref','ft','ft_tool'} for v in groups.values())
lengths=collections.Counter(); valid=[]; bad=[]
for (slot,cond,trial),a in sorted(groups.items()):
 lens=tuple(a[k].shape[0] for k in ('x','x_ref','ft','ft_tool')); lengths.update([lens])
 if lens[0]!=lens[1] or lens[0]==0:bad.append((slot,cond,lens));continue
 ref=a['x_ref'][:,:3]; obs=a['x'][:,:3]
 # Reference and observation correspond by row index only; no time synchronization metadata was provided.
 err=obs-ref
 valid.append((slot,cond,err,tuple(lens)))
def stats(rows,offset):
 # per-trial equal weighting and pooled rows separately
 vec=[(e-offset) for _,_,e,_ in rows]
 norms=[np.linalg.norm(e,axis=1) for e in vec]
 return {'trials':len(rows),'rows':sum(len(e) for e in vec),'bias_xyz':np.mean([e.mean(axis=0) for e in vec],axis=0).tolist(),'trial_equal_mean_norm':float(np.mean([n.mean() for n in norms])),'trial_equal_rms_norm':float(np.sqrt(np.mean([np.mean(n*n) for n in norms]))),'pooled_rms_norm':float(np.sqrt(np.mean(np.concatenate(norms)**2))),'max_norm':float(max(n.max() for n in norms))}
# Frozen split before fitting: slots 1–3 versus slot 4; no same slot in training/test.
train=[r for r in valid if r[0] in ('1','2','3')];hold=[r for r in valid if r[0]=='4'];assert train and hold and not ({r[0] for r in train}&{r[0] for r in hold})
bias=np.mean([e.mean(axis=0) for _,_,e,_ in train],axis=0)
out={'source_url':u,'archive_sha256':hashlib.sha256(b).hexdigest(),'license':'CC-BY-4.0','archive_bytes':len(b),'trials':len(groups),'numeric_csv':sum(x.filename.endswith('.csv') for x in allf),'images_not_opened':sum(x.filename.endswith('.jpg') for x in allf),'paired_trials':len(valid),'excluded_length_mismatch':len(bad),'excluded_counts_by_slot':dict(collections.Counter(x[0] for x in bad)),'all_slots':dict(collections.Counter(x[0] for x in groups)),'paired_groups':{s:sorted(set(c for ss,c,_,_ in valid if ss==s)) for s in ('1','2','3','4')}, 'trial_shape_counts':{'num_distinct_length_tuples':len(lengths),'all_four_equal':sum(n for lens,n in lengths.items() if len(set(lens))==1),'min_position_rows':min(lens[0] for lens in lengths),'max_position_rows':max(lens[0] for lens in lengths)}, 'unit':'raw source Cartesian coordinate unit, not stated in metadata; no conversion','time_alignment':'row-index assumption only; no timestamps; not a validated dynamic error','fit_method':'training slot 1-3 mean residual, equal weights per trial; no other model, no actuation','training_bias_xyz':bias.tolist(),'train_baseline':stats(train,np.zeros(3)),'train_offset':stats(train,bias),'holdout_baseline':stats(hold,np.zeros(3)),'holdout_offset':stats(hold,bias),'holdout_per_condition':{c:{'baseline':stats([r for r in hold if r[1]==c],np.zeros(3)),'offset':stats([r for r in hold if r[1]==c],bias)} for c in sorted(set(r[1] for r in hold))},'claims':{'reference_not_simulation':True,'actual_controller_reported_not_independent_external':True,'force_torque_unit_unknown_not_used':True,'quaternion_convention_unknown_not_used':True,'images_read':False,'hardware':False,'trained_operational_model':False,'transfer_permitted':False}}
print(json.dumps(out,separators=(',',':'),allow_nan=False))
