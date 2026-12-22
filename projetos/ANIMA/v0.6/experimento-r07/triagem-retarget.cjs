/* ÂNIMA V0.6: triagem opt-in de personagens fictícios, sem alterar clipes. */
'use strict';
const SCALES=[1,.72,.45], cap=x=>Math.max(0,Math.min(8,x));
const profiles=['humanoide','quadrupede'];
function audit({imp,col,asset,clip,feet,stance,amostras=13}){
 if(!Array.isArray(feet)||!feet.length||new Set(feet).size!==feet.length||!Array.isArray(stance)||stance.length!==amostras||!Number.isInteger(amostras)||amostras<3||amostras>121)throw Error('Contatos explícitos exigidos');
 const ids=feet.map(f=>asset.nodes.findIndex(n=>n.name===f));
 if(ids.some(i=>i<0)||stance.some(f=>!Array.isArray(f)||new Set(f).size!==f.length||f.some(n=>!feet.includes(n))))throw Error('Contato fora do rig');
 const rest=imp.pose(asset,null,0), floor=Math.min(...ids.map(i=>rest.world[i][13]));
 const h=Math.max(...rest.world.map(m=>m[13]))-Math.min(...rest.world.map(m=>m[13]));
 if(!(h>.001))throw Error('Rig sem escala de referência');
 let contacts=0,errs=0,slide=0,intervals=0,pairs=0,frames=0,prev=null,motion=0;
 for(let i=0;i<amostras;i++){
  const a=imp.pose(asset,clip,i*clip.duration/(amostras-1));
  const p=ids.map(j=>a.world[j].slice(12,15));
  const marked=new Set(stance[i]);
  for(let k=0;k<p.length;k++)if(marked.has(feet[k])){
   contacts++;errs+=Math.abs(p[k][1]-floor)/h;
   if(prev?.marked.has(feet[k])){intervals++;slide+=Math.hypot(p[k][0]-prev.p[k][0],p[k][2]-prev.p[k][2])/h;}
  }
  if(prev)motion+=p.reduce((s,x,j)=>s+Math.hypot(...x.map((v,k)=>v-prev.p[j][k]))/h,0);
  const n=a.meshes.reduce((s,m)=>s+col.scan(m).intersections,0);pairs+=n;frames+=Number(n>0);
  prev={p,marked};
 }
 if(!contacts||!intervals)throw Error('Janela sem apoio suficiente');
 return {amostras,contacts,intervals,distanciaDoPisoMedia:errs/contacts,deslizamentoMedio:slide/intervals,pares:pairs,quadrosComCruzamento:frames,movimento:motion};
}
function score(x,base){
 const ratio=base.movimento>1e-7?x.movimento/base.movimento:1;
 return {ratio,custo:cap(x.distanciaDoPisoMedia*8)+cap(x.deslizamentoMedio*12)+x.quadrosComCruzamento/x.amostras+
  (ratio<.65?2+(.65-ratio)*3:0)+(ratio>1.3?(ratio-1.3)*.3:0)};
}
function avaliar(cfg){
 const xs=SCALES.map(scale=>{const clip=cfg.imp.retarget(cfg.source,cfg.asset,cfg.sourceClip,null,{fps:12,limitScale:scale});const x=audit({...cfg,clip});return {scale,...x};});
 return xs.map(x=>({...x,...score(x,xs[0])}));
}
class Memoria{
 #map=new Map();#ids=new Set();
 constructor({optIn=false}={}){this.optIn=optIn===true;}
 observar(id,contexto,rows){
  if(!this.optIn||this.#ids.has(id)||this.#ids.size>=72)return false;
  if(!profiles.includes(contexto)||typeof id!=='string'||!/^procedural-[0-9-]{1,28}$/.test(id)||
  !Array.isArray(rows)||rows.length!==SCALES.length||rows.some((x,i)=>x.scale!==SCALES[i]||!Number.isFinite(x.custo)||!Number.isFinite(x.ratio)))throw Error('Episódio sintético inválido');
  this.#ids.add(id);
  const d=this.#map.get(contexto)||SCALES.map(scale=>({scale,n:0,soma:0,preservados:0}));
  rows.forEach((x,i)=>{d[i].n++;d[i].soma+=x.custo;d[i].preservados+=Number(x.ratio>=.65);});
  this.#map.set(contexto,d);
  return true;
 }
 sugerir(contexto){
  const d=this.#map.get(contexto);
  if(!this.optIn||!d||d[0].n<3)return {status:'abster',scale:1,motivo:'memória insuficiente ou perfil novo'};
  const admissiveis=d.filter(x=>x.preservados===x.n).map(x=>({...x,custo:(x.soma+2*d[0].soma/d[0].n)/(x.n+2)})).sort((a,b)=>a.custo-b.custo||b.scale-a.scale);
  if(!admissiveis.length||admissiveis[0].scale===1||d[0].soma/d[0].n-admissiveis[0].custo<.01)return {status:'abster',scale:1,motivo:'sem ganho robusto preservando movimento'};
  return {status:'candidato-para-conferencia',scale:admissiveis[0].scale};
 }
 exportar(){return {schema:'anima-triagem-retarget/1',episodios:this.#ids.size,arestas:[...this.#map].flatMap(([contexto,ls])=>ls.map(x=>({contexto,...x})))};}
}
module.exports={audit,score,avaliar,Memoria};
