"use strict";
/* Real ÂNIMA rig/skin/GLB/parse modules are extracted from the pinned official HTML, not reimplemented. */
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),assert=require("node:assert/strict");
const outRoot=path.resolve(process.argv[2]),extracted=path.join(outRoot,"extracted");
fs.mkdirSync(extracted,{recursive:false});
const html=fs.readFileSync(path.join(__dirname,"ANIMA-previa.html"),"utf8");
const scripts=[...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi)].map(m=>m[1]);
for(const [name,match] of [["rig.js","else root.AnimaRig=api"],["skin.js","else root.AnimaSkin=api"],["glb.js","else root.AnimaGLB=api"],["import.js","else root.AnimaImport=api"]]){
 const found=scripts.filter(s=>s.includes(match));assert.equal(found.length,1);fs.writeFileSync(path.join(extracted,name),found[0],"utf8");
}
const R=require(path.join(extracted,"rig.js")),S=require(path.join(extracted,"skin.js")),G=require(path.join(extracted,"glb.js")),I=require(path.join(extracted,"import.js")),M=require("./anima-manequim.js");
const root=__dirname,python=process.env.ANIMA_MANEQUIM_PYTHON;
if(!python||!path.isAbsolute(python))throw Error("Configure Python existente por caminho absoluto");
const runner=path.join(root,"manequim_cpu","run_manequim.py");
const run=d=>JSON.parse(cp.execFileSync(python,["-B","-I",runner],{input:JSON.stringify(d),encoding:"utf8",timeout:20000,maxBuffer:1024*1024}));
const rig=R.rig({joints:{root:[0,0,0],jointA:[0,.4,0],jointB:[1,.4,0],tip:[1.8,.4,0]},bones:[["root","jointA"],["jointA","jointB"],["jointB","tip"]]});
const mesh=S.generate(rig,{radius:.05,sides:6,rings:3});
function fixture(seed,joint){
 const duration=1.28,keys=17,angles=[],quadros=[];
 for(let k=0;k<keys;k++){
  const t=k*.08,q=k/(keys-1),sign=joint==="jointA"?1:-1,
        theta=sign*(11+seed%6+7*q+(joint==="jointA"?24:17)*Math.sin(Math.PI*q));
  const rad=theta*Math.PI/180,cx=40+.25*k,cy=40-.1*k;
  const box=(x,y)=>[x-2,y-2,4,4],a=box(cx,cy),b=box(cx+20*Math.cos(rad),cy+20*Math.sin(rad));
  angles.push(theta);quadros.push({t,caixas:k%3===0&&k>0?[b,a]:[a,b]});
 }
 return {duration,angles,input:{schema:"anima.virtual-markers.v1",quadros}};
}
const target={jointA:{child:"jointB",origin:[0,.4,0],length:1},jointB:{child:"tip",origin:[1,.4,0],length:.8}};
function expected(theta,joint){const v=target[joint],rad=theta*Math.PI/180;return [v.origin[0]+v.length*Math.cos(rad),v.origin[1]+v.length*Math.sin(rad),v.origin[2]]}
function score(clip,fx,joint){
 let errors=[];for(let i=0;i<fx.angles.length;i++){
  const p=R.forward(rig,R.sample(clip,fx.input.quadros[i].t))[target[joint].child];
  errors.push(R.norm(R.sub(p,expected(fx.angles[i],joint)))/target[joint].length);
 }
 return {max:Math.max(...errors),rmse:Math.sqrt(errors.reduce((s,x)=>s+x*x,0)/errors.length)};
}
function main(out){
 const cases=[],seeds=[[17,"train"],[61,"holdout"],[103,"holdout"]];let last;
 for(const [seed,split]of seeds)for(const joint of ["jointA","jointB"]){
  const f=fixture(seed,joint),raw=run(f.input),result=M.convert(raw,rig,joint,R);
  assert.equal(result.estado,"candidate_clip",JSON.stringify(result));
  assert.equal(result.homologado,false);assert.equal(result.axis,"local-Z");
  const clip=result.clip;
  // Same native importer/FK against a favorable baseline with true endpoint angles.
  const baseline=R.validateClip({schema:"anima.clip/1",name:"Endpoints",duration:f.duration,keys:[
   {bone:joint,t:0,rotation:[0,0,f.angles[0]]},{bone:joint,t:f.duration,rotation:[0,0,f.angles.at(-1)]}]},rig);
  const before=score(baseline,f,joint),after=score(clip,f,joint);
  assert.deepEqual(R.validateClip(JSON.parse(JSON.stringify(clip)),rig),clip);
  // Real GLB export and independent ANIMA importer. Only the declared bone rotates.
  const bytes=G.encode(mesh,rig,clip),asset=I.parse(bytes);
  assert.equal(asset.clips.length,1);assert.equal(asset.clips[0].tracks.length,1);
  const track=asset.clips[0].tracks[0],childIndex=asset.nodes.findIndex(n=>n.name===target[joint].child);
  assert.equal(asset.nodes[track.node].name,joint);assert.ok(childIndex>=0);
  let glbMax=0;
  for(let i=0;i<f.angles.length;i++){
   const pose=I.pose(asset,asset.clips[0],f.input.quadros[i].t),p=I.point(pose.world[childIndex],[0,0,0]);
   glbMax=Math.max(glbMax,R.norm(R.sub(p,expected(f.angles[i],joint)))/target[joint].length);
  }
  cases.push({seed,split,joint,frames:f.angles.length,baseline:before,candidate:after,glb_max:glbMax,one_track:track.path==="rotation"});
  assert.ok(glbMax<.002,"GLB roundtrip exceeds gate "+glbMax);
  if(seed===61&&joint==="jointB"){fs.writeFileSync(path.join(out,"example-result.json"),JSON.stringify(raw,null,2));fs.writeFileSync(path.join(out,"example-clip.json"),JSON.stringify(clip,null,2));fs.writeFileSync(path.join(out,"example.glb"),bytes);last={f,raw};}
 }
 // Failures retained. No implicit remapping or wrap interpolation.
 assert.ok(last);
 const test=(fn)=>{const x=structuredClone(last.f.input);fn(x);return M.convert(run(x),rig,"jointB",R).estado==="abster";};
 const guards={
  missing:test(x=>x.quadros[3].caixas.pop()),
  length:test(x=>x.quadros[3].caixas[1][0]+=8),
  duplicate_time:test(x=>x.quadros[3].t=x.quadros[2].t),
  unknown_bone:M.convert(last.raw,rig,"unknown",R).estado==="abster",
  terminal_bone:M.convert(last.raw,rig,"tip",R).estado==="abster",
  multi_axis:(()=>{const v=structuredClone(last.raw);v.clip.keys[3].rotation[0]=10;return M.convert(v,rig,"jointB",R).estado==="abster";})(),
  wrap:(()=>{const v=structuredClone(last.raw);v.clip.keys[2].rotation=[0,0,179];v.clip.keys[3].rotation=[0,0,-179];v.expected_normalized[2]=[Math.cos(179*Math.PI/180),Math.sin(179*Math.PI/180),0];v.expected_normalized[3]=[Math.cos(-179*Math.PI/180),Math.sin(-179*Math.PI/180),0];return M.convert(v,rig,"jointB",R).estado==="abster";})(),
  original_import_strict:(()=>{try{R.validateClip(last.raw,rig);return false}catch{return true}})()
 };
 assert.ok(Object.values(guards).every(Boolean),JSON.stringify(guards));
 const summary={};for(const split of ["train","holdout"]){let a=cases.filter(c=>c.split===split);summary[split]={clips:a.length,frames:a.reduce((s,c)=>s+c.frames,0),baseline_rmse:a.reduce((s,c)=>s+c.baseline.rmse,0)/a.length,candidate_rmse:a.reduce((s,c)=>s+c.candidate.rmse,0)/a.length,max_candidate:Math.max(...a.map(c=>c.candidate.max)),max_glb:Math.max(...a.map(c=>c.glb_max))};}
 const h=summary.holdout,gate=h.candidate_rmse<=.3*h.baseline_rmse&&h.max_candidate<.002&&h.max_glb<.002;
 const receipt={schema:"anima.manequim.cpu.consumer.v1",predeclared:{holdout_seeds:[61,103],baseline:"native clip from true endpoints (favorable)",rmse_gain_min:.7,max_fk_error_normalized:.002,max_glb_error_normalized:.002},summary,cases,guards,gate,limits:["virtual markers only","one local-Z joint at a time, independent clips", "known local XY link; no simultaneous multi-axis or body pose", "synthetic chain, no hardware", "no automatic approval"]};
 fs.writeFileSync(path.join(out,"receipt.json"),JSON.stringify(receipt,null,2));console.log(JSON.stringify({summary,guards,gate}));if(!gate)process.exitCode=2;
}
try{main(process.argv[2]);}catch(e){console.error(e);process.exitCode=1;}

