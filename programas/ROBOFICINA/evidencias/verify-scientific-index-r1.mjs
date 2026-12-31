import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {execFileSync} from "node:child_process";
import {fileURLToPath} from "node:url";

function verifyIndex(index, read, digest, getBlob) {
  const report = { checks: [], files_checked: 0, sha_pairs: 0, errors: [] };
  const check = (ok, label) => { if (ok) report.checks.push(label); else report.errors.push(label); };
  const unique = a => new Set(a).size === a.length;
  check(index.schema === "roboficina.scientific-documentary-index/1" && index.state === "candidate_documentary_only" && index.physical_approval === false && index.transfer_permitted === false, "status gates");
  check(index.dossiers.length === index.counts.dossiers && unique(index.dossiers.map(x=>x.id)), "dossier IDs");
  check(index.files.length === index.counts.files && unique(index.files.map(x=>x.commit+":"+x.path)), "file IDs");
  check(index.sources.length === index.counts.source_entries && unique(index.sources.map(x=>x.d+":"+x.id)), "source IDs within dossiers");
  const keys = new Set(index.sources.map(x=>x.canonical));
  check(keys.size===index.counts.canonical_source_keys && [...keys].filter(x=>x.startsWith("internal:")).length===index.counts.internal_cross_refs && [...keys].filter(x=>!x.startsWith("internal:")).length===index.counts.external_source_keys, "canonical keys");
  check(index.sources.every(x=>typeof x.canonical==="string" && x.canonical.length>0 && x.rights && x.state), "rights and source state present");
  const cache=new Map(), groups=new Set(index.dossiers.map(x=>x.id));
  for (const f of index.files) {
    const safe=/^[0-9a-f]{40}$/.test(f.commit)&&/^[0-9a-f]{40}$/.test(f.git_blob_sha1)&&/^[0-9a-f]{64}$/.test(f.sha256_utf8)&&/^programas\/ROBOFICINA\/evidencias\/[A-Za-z0-9_.\/-]+$/.test(f.path)&&!f.path.split("/").some(v=>v===".."||v==="."||v==="")&&groups.has(f.group);
    check(safe,"safe path "+f.path); if(!safe) continue;
    try {const bytes=read(f), val=digest(bytes);check(val.sha256===f.sha256_utf8&&val.bytes===f.bytes_utf8&&getBlob(f)===f.git_blob_sha1,"immutable pin "+f.path);cache.set(f.path.split("/").pop(),bytes);report.files_checked++;} catch(e){report.errors.push("read "+f.path+": "+String(e));}
  }
  const json=key=>JSON.parse(cache.get(key).toString());
  try{
    for (const [file,qa,field] of [["fdm-observations-r2.csv","fdm-qa-r2.json","dataset_sha256"],["fdm-graph-r2.json","fdm-qa-r2.json","metadata_sha256"],["fdm-fit-geometry-data-r3.json","fdm-fit-geometry-qa-r3.json","dataset_sha256"],["fdm-mechanical-data-r4.json","fdm-mechanical-qa-r4.json","data_sha256"],["soft-civil-data-r1.json","soft-civil-qa-r1.json","data_sha256"]]){
      check(digest(cache.get(file)).sha256===json(qa)[field],"data QA linkage "+file); report.sha_pairs++;
    }
    const r2=json("fdm-qa-r2.json"), r3=json("fdm-fit-geometry-data-r3.json"), r4=json("fdm-mechanical-data-r4.json"), q4=json("fdm-mechanical-qa-r4.json"), soft=json("soft-civil-qa-r1.json"), cal1=json("fisica-validacao-dados-r1.json"), cal2=json("fisica-dados-reais-r2.json"), cal3=json("qa.json");
    check(cache.get("fdm-observations-r2.csv").toString().trim().split("\n").length-1===231&&r2.aggregate_axis_observations===693&&r2.raw_replicates_available===0&&r2.mean_based_sign_contradictions_gt_0_015mm===53,"FDM R2 aggregation and MPE HOLD");
    check(r3.sources[0].rows.length===27&&new Set(r3.sources[0].rows.map(x=>JSON.stringify([x.infill_fraction,x.nominal_clearance_mm,x.layer_mm]))).size===9&&r3.sources[1].rows.length===7&&r3.sources[1].observed_raw_samples===0,"FDM R3 sample unit separation");
    check(r4.sources[0].rows.length===18&&r4.sources[0].rows.reduce((n,x)=>n+x.UTS_MPa_replicates.length,0)===54&&r4.sources[0].rows.every(x=>x.UTS_MPa_replicates.length===x.elongation_pct_replicates.length)&&q4.creep.runs===39&&q4.creep.condition_count===27&&q4.creep.exact_12x_rate_matches===25,"FDM R4 distinct observations and HOLD");
    check(soft.source1.observed_non_null+soft.source1.missing_null===84&&soft.source1.observed_zeros===2&&soft.source2.trials===15&&soft.source2.sim_independent_predictions===0&&soft.source4.converted_force_values===0,"Soft zeros, missing, no fake calibration");
    check(cal1.records.length===13&&cal1.records.every(x=>x.transfer_permitted===false),"Calibration R1 references only");
    check(cal2.copper.train_baseline.trials+cal2.copper.holdout_baseline.trials===300&&cal2.copper.train_baseline.rows+cal2.copper.holdout_baseline.rows===159675&&cal2.slosh.training_baseline.samples_matched+cal2.slosh.holdout_baseline.samples_matched===3204&&cal2.abstention===true&&cal2.imported===false,"Calibration R2 paired units");
    check(cal3.passed===43&&cal3.fixture_positive.promotion===false&&cal3.fixture_positive.independent_evidence_authenticated===false&&cal3.promoted===false&&cal3.r2_actual_gaps.state==="documentary_only","Calibration R3 synthetic QA not physical");
  }catch(e){report.errors.push("semantic checks: "+String(e));}
  report.passed=report.errors.length===0;
  return report;
}

export {verifyIndex};
if(process.argv[1] && fileURLToPath(import.meta.url)===process.argv[1]){
  const index=JSON.parse(readFileSync(new URL("./scientific-index-r1.json",import.meta.url),"utf8"));
  const git=(args)=>execFileSync("git",args,{cwd:process.cwd(),maxBuffer:8*1024*1024,stdio:["ignore","pipe","pipe"]});
  const result=verifyIndex(index,f=>git(["show",f.commit+":"+f.path]),
     b=>({sha256:createHash("sha256").update(b).digest("hex"),bytes:b.length}),
     f=>git(["rev-parse",f.commit+":"+f.path]).toString("utf8").trim());
  process.stdout.write(JSON.stringify(result,null,2)+"\n");
  if(!result.passed)process.exitCode=1;
}
