// Offline documentary QA; no device, hardware, optimizer, or API access.
export function validateRecord(row,sources,schema){
  if(!row || typeof row!=="object")throw Error("row");
  for(const k of schema.required)if(!(k in row))throw Error("missing "+k);
  if(!sources.some(x=>x.id===row.source))throw Error("unknown source");
  if(!schema.kinds.includes(row.kind)||!Object.hasOwn(schema.unit_map,row.unit))throw Error("kind/unit");
  if(!Number.isFinite(row.value)||typeof row.context!=="string"||!row.context.trim()||row.transfer_permitted!==false)throw Error("value/context/transfer");
  if(row.unit==="count" && (!Number.isInteger(row.value)||row.value<0))throw Error("count");
  if(row.uncertainty!==null && (typeof row.uncertainty!=="object" || row.uncertainty.type!=="vendor_typical_relative_range" || !Number.isFinite(row.uncertainty.fraction) || row.uncertainty.fraction<0))throw Error("uncertainty");
  // The supplementary corpus has no native local measurement evidence. Do not accept an invented assertion.
  if(row.kind==="local_measurement")throw Error("local measured evidence unsupported by this supplement");
  return true;
}
export function toSI(v,u){
  if(!Number.isFinite(v))throw Error("number");
  const factors={um:1e-6,urad:1e-6,rpm:2*Math.PI/60,"kgf.cm":0.0980665,V:1,A:1,"1":1,count:1};
  if(!Object.hasOwn(factors,u))throw Error("unit");
  return v*factors[u];
}
export function checkIndependentGroups(cal,val){
 if(!Array.isArray(cal)||!Array.isArray(val)||!cal.length||!val.length||cal.some(x=>typeof x!=="string"||!x)||val.some(x=>typeof x!=="string"||!x))throw Error("group");
 if(new Set(cal).size!==cal.length||new Set(val).size!==val.length||cal.some(x=>val.includes(x)))throw Error("leakage");
 return true;
}
export function compareSynthetic(ref,pred){
 if(!Array.isArray(ref)||!Array.isArray(pred)||ref.length!==pred.length||ref.length===0||![...ref,...pred].every(Number.isFinite))throw Error("paired finite arrays");
 const errors=pred.map((v,i)=>v-ref[i]); const mean=errors.reduce((a,b)=>a+b,0)/errors.length;
 return {n:errors.length,bias:mean,mae:errors.map(Math.abs).reduce((a,b)=>a+b,0)/errors.length,rmse:Math.sqrt(errors.map(v=>v*v).reduce((a,b)=>a+b,0)/errors.length),maxAbs:Math.max(...errors.map(Math.abs)),synthetic:true,physical_validation:false}
}
export function selftest(sources,measurements,schema){
 const checks=[];
 function ok(name,f){if(!f())throw Error(name);checks.push(name);}
 function reject(name,f){let caught=false;try{f()}catch{caught=true}ok(name,()=>caught)}
 function near(a,b){return Math.abs(a-b)<1e-12}
 ok("16 source ids distinct",()=>new Set(sources.map(s=>s.id)).size===sources.length);
 ok("16 source URLs distinct",()=>new Set(sources.map(s=>s.url)).size===sources.length);
 ok("13 records valid",()=>measurements.every(v=>validateRecord(v,sources,schema)));
 ok("records unique",()=>new Set(measurements.map(v=>v.id)).size===measurements.length);
 ok("um conversion",()=>near(toSI(91.1,"um"),0.0000911));
 ok("urad conversion",()=>near(toSI(71.2,"urad"),0.0000712));
 ok("rpm conversion",()=>near(toSI(220,"rpm"),220*2*Math.PI/60));
 ok("kgf.cm conversion",()=>near(toSI(0.94,"kgf.cm"),0.09218251));
 ok("unknown uncertainty retained",()=>measurements.find(x=>x.kind==="extrapolated").uncertainty===null);
 ok("different groups",()=>checkIndependentGroups(["config-A/run-1"],["config-B/run-2"]));
 reject("leakage",()=>checkIndependentGroups(["same"],["same"]));
 reject("empty group",()=>checkIndependentGroups([],["x"]));
 reject("missing sources",()=>validateRecord({...measurements[0],source:"fabricated"},sources,schema));
 reject("promote",()=>validateRecord({...measurements[0],transfer_permitted:true},sources,schema));
 reject("unsupported local measured",()=>validateRecord({...measurements[0],kind:"local_measurement"},sources,schema));
 reject("invalid unit",()=>toSI(2,"unknown"));
 reject("unknown incorrectly numeric",()=>validateRecord({...measurements[0],value:null},sources,schema));
 reject("bad uncertainty",()=>validateRecord({...measurements[0],uncertainty:{type:"vendor_typical_relative_range",fraction:-1}},sources,schema));
 reject("unpaired",()=>compareSynthetic([0,1],[0]));
 const a=compareSynthetic([0,0,0],[1,-1,0]),b=compareSynthetic([0,0,0],[0,0,0]);
 ok("bias not MAE",()=>near(a.bias,0)&&near(a.mae,2/3)&&near(a.rmse,Math.sqrt(2/3))&&a.maxAbs===1);
 ok("zero difference only synthetic",()=>b.rmse===0&&b.physical_validation===false);
 return {checks,passed:checks.length,fixture_a:a,fixture_b:b,training:false,hardware:false,imported:false};
}
