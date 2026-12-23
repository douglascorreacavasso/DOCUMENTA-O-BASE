"""Predeclared independent friction and seed holdouts, virtual point masses."""
import sys,os,json,statistics,subprocess,hashlib
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent;r=Path(os.getenv("GENESIS_REPO",D.parent));sys.path.insert(0,str(r))
from genesis.physics import simulate,evolve
from genesis.robust_evolution import arm
seeds=(211,251,307,359,401,467,503,557);held=(.19,.51,.86,1.24)
def assess(g):
    out=[]
    for f in held:
        raw=simulate(np.asarray(g)[None,:],device="numpy",steps=300,friction=f)
        out.append({"friction":f,"displacement_virtual_m":raw["fitness"][0],"work_simulated":raw["work"][0],"contacts_simulated":raw["contacts"][0]})
    return out
rows=[]
for j,s in enumerate(seeds):
    a=arm(s,robust=False);b=arm(s,robust=True)
    direct=evolve(method="own",seed=s,population=8,generations=6,device="numpy",steps=300)
    assert a["chosen_primary"]==direct["best_m"] and np.array_equal(a["genome"],direct["genome"])
    assert (a["primary_evals"],a["diagnostic_evals"])==(b["primary_evals"],b["diagnostic_evals"])==(56,24)
    ah,bh=assess(a["genome"]),assess(b["genome"])
    dh=statistics.mean(x["displacement_virtual_m"] for x in bh)-statistics.mean(x["displacement_virtual_m"] for x in ah)
    dp=b["chosen_primary"]-a["chosen_primary"]
    rows.append({"seed":s,"split":"calib" if j<2 else "holdout","A":a,"B":b,"A_holdout":ah,"B_holdout":bh,"delta_holdout":dh,"delta_primary":dp,"native_exact":True})
    print(s,j,dp,dh,flush=True)
h=[v for v in rows if v["split"]=="holdout"]
metrics={"holdout_mean_delta":statistics.mean(v["delta_holdout"] for v in h),"primary_mean_delta":statistics.mean(v["delta_primary"] for v in h),"nonnegative_seeds":sum(v["delta_holdout"]>=0 for v in h),"mean_A_holdout":statistics.mean(statistics.mean(x["displacement_virtual_m"] for x in v["A_holdout"]) for v in h),"mean_B_holdout":statistics.mean(statistics.mean(x["displacement_virtual_m"] for x in v["B_holdout"]) for v in h)}
dep=str(Path(np.__file__).resolve().parent.parent)
code="""import sys,runpy
sys.path.insert(0,sys.argv.pop(1));sys.path.insert(0,sys.argv.pop(1));sys.argv=['genesis.robust_evolution',*sys.argv[1:]]
runpy.run_module('genesis.robust_evolution',run_name='__main__')
"""
q=subprocess.run([sys.executable,'-B','-I','-c',code,str(r),dep,'--seed','211','--robust-synthetic'],capture_output=True,text=True)
assert q.returncode==0,q.stderr
assert json.loads(q.stdout)==rows[0]["B"]
invalid=subprocess.run([sys.executable,'-B','-I','-c',code,str(r),dep,'--seed','211'],capture_output=True,text=True);assert invalid.returncode!=0
guard=False
try:arm(-1,robust=True)
except ValueError:guard=True
assert guard
checks={"positive_holdout":metrics["holdout_mean_delta"]>0,"primary_nonnegative":metrics["primary_mean_delta"]>=0,"seeds_4_of_6":metrics["nonnegative_seeds"]>=4,"same_budget":True,"native_baseline_exact":True,"CLI_API_parity":True,"opt_in_guard":True}
out={"metrics":metrics,"checks":checks,"gate":all(checks.values()),"rows":rows,"friction_holdout":held,"physics_sha256":hashlib.sha256((r/"genesis/physics.py").read_bytes()).hexdigest(),"scope":"pure virtual point masses, 80 physics evals per arm per seed + independent 4 heldout; exact native verification separate"}
(D/'receipt.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!="rows"},indent=2))
if not out["gate"]:sys.exit(2)
