"""Opt-in robust selection experiment in virtual 2D point-mass simulation."""
import argparse,json,statistics,math
import numpy as np
from .physics import DIM,simulate,evolve
TRAIN=(.35,1.05)

def arm(seed,*,robust=False):
    if type(seed) is not int or not 0<=seed<2**32:raise ValueError("seed integer 0..2**32-1")
    rng=np.random.default_rng(seed);pop=rng.uniform(-1,1,(8,DIM));scores=np.array(simulate(pop,device="numpy",steps=300)["fitness"])
    i=int(scores.argmax());champ=pop[i].copy();best=float(scores[i]);primary=8;diagnostics=0;archive={};history=[]
    for cycle in range(6):
        indices=rng.integers(0,8,8);noise=rng.normal(0,.20,pop.shape);parents=pop[indices].copy()
        if robust and archive:
            ranked=sorted(archive.values(),key=lambda v:(-v["mean"],-v["worst"],-v["primary"],v["key"]))
            for j in range(4):parents[j+4]=ranked[j%len(ranked)]["genome"]
        trial=np.clip(parents+noise,-1,1);new=np.array(simulate(trial,device="numpy",steps=300)["fitness"]);primary+=len(trial)
        i=int(new.argmax())
        if float(new[i])>best:best=float(new[i]);champ=trial[i].copy()
        # Top primary candidates, always including measured historical champion.
        ordered=sorted([(float(v),g.copy()) for g,v in zip(trial,new)]+[(best,champ.copy())],key=lambda t:-t[0])
        chosen=[];keys=set()
        for v,g in ordered:
            key=tuple(map(float,g))
            if key not in keys:chosen.append((v,g,key));keys.add(key)
            if len(chosen)==2:break
        if len(chosen)!=2:raise RuntimeError("insufficient distinct diagnostic candidates")
        batch=np.array([x[1] for x in chosen]);diags=[simulate(batch,device="numpy",steps=300,friction=f)["fitness"] for f in TRAIN];diagnostics+=4
        for j,(v,g,key) in enumerate(chosen):
            metrics=[v,float(diags[0][j]),float(diags[1][j])]
            archive[key]={"key":key,"genome":g,"primary":v,"train":metrics,"mean":statistics.mean(metrics),"worst":min(metrics)}
        replace=new>scores;pop[replace]=trial[replace];scores[replace]=new[replace]
        history.append({"cycle":cycle,"best_primary":best,"archive_size":len(archive),"diagnostic_primary":[x[0] for x in chosen]})
    final=champ.copy();chosen_primary=best
    if robust:
        eligible=[v for v in archive.values() if v["primary"]>=best-.02]
        if not eligible:raise RuntimeError("no measured champion")
        best_robust=sorted(eligible,key=lambda v:(-v["mean"],-v["primary"],v["key"]))[0]
        final=best_robust["genome"].copy();chosen_primary=best_robust["primary"]
    assert primary==56 and diagnostics==24
    return {"seed":seed,"mode":"robust_archive" if robust else "exact_native_with_diagnostics","genome":final.tolist(),"best_primary":best,"chosen_primary":chosen_primary,"primary_evals":primary,"diagnostic_evals":diagnostics,"history":history,"scope":"virtual_2d_masses_only"}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--seed",required=True,type=int);p.add_argument("--robust-synthetic",action="store_true")
    a=p.parse_args()
    if not a.robust_synthetic:p.error("explicit --robust-synthetic required")
    print(json.dumps(arm(a.seed,robust=True),allow_nan=False))
if __name__=="__main__":main()
