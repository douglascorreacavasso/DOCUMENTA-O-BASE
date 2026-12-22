'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const {Memoria,avaliar,audit}=require('./triagem-retarget.cjs');
const source=fs.readFileSync(path.join(__dirname,'..','ANIMA-previa.html'),'utf8');
const js=[...source.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
const box={TextEncoder,TextDecoder,console};
for(const i of [0,1,2,4,7,8])vm.runInNewContext(js[i],box);
const A=box.Anima,R=box.AnimaRig,S=box.AnimaSkin,E=box.AnimaGLB,imp=box.AnimaImport,col=box.AnimaCollision;
const cases=['humanoide','quadrupede'];
function dados(body,seed,reserva,estresse=false){
 const feet=body==='humanoide'?['pernaE2','pernaD2']:['FE2','FD2','TE2','TD2'];
 const b=R.rig(A.skeleton(body,0,false)),dur=1.6+(seed%6)*.09,
       key=(bone,t,a)=>({bone,t,rotation:[a,0,0]});
 const target=b.map(x=>({...x,offset:x.offset.map((v,i)=>i===1?v*(reserva?1.14+seed%5*.03:.83+seed%7*.04):v*(reserva?.84+seed%3*.08:1+.03*(seed%6)))}));
 const n=9,k=[];
 for(let i=0;i<n;i++){
   const u=i/(n-1),phase=u*2*Math.PI,w=(seed%4+1)*.15;
   for(let j=0;j<feet.length;j++){
    const f=feet[j],b1=f.slice(0,-1)+'1',amp=estresse?115:(seed%3+1)*9+14;
    const gait=Math.max(0,Math.sin(phase+Math.PI*(j%2)))*(reserva?1.25:.85);
    k.push(key(b1,dur*u,amp*gait+Math.sin(phase+w)*2),key(f,dur*u,-amp*.7*gait));
   }
 }
 const clip={schema:'anima.clip/1',name:'Procedural '+seed,duration:dur,keys:k};
 const empty={schema:'anima.clip/1',name:'Pose de repouso',duration:dur,keys:[key(target[0].id,0,0),key(target[0].id,dur,0)]};
 const pack=(bones,cl)=>imp.parse(E.encode(S.generate(bones,{radius:.04,sides:4,rings:3}),bones,cl));
 const src=pack(b,clip),dst=pack(target,empty),amostras=13;
 const stance=Array.from({length:amostras},(_,i)=>feet.filter((_,j)=>Math.sin(i*2*Math.PI/(amostras-1)+Math.PI*(j%2))<=.04));
 return {imp,col,source:src,asset:dst,sourceClip:src.clips[0],feet,stance,amostras};
}
const train=[11,19,23,27,31,45],reserve=[101,106,111,118],h=new Memoria({optIn:true});
assert.equal(new Memoria().sugerir('humanoide').status,'abster');
assert.equal(h.sugerir('desconhecido').status,'abster');
for(const body of cases)for(const seed of train){
 const x=dados(body,seed,false),r=avaliar(x);
 assert(h.observar('procedural-'+seed+'-'+Number(body==='quadrupede'),body,r));
 assert(!h.observar('procedural-'+seed+'-'+Number(body==='quadrupede'),body,r));
}
const snap=JSON.stringify(h.exportar()),rows=[];
for(const body of cases)for(const seed of reserve){
 const opts=avaliar(dados(body,seed,true)),p=h.sugerir(body),n=opts[0];
 const candidato=opts.find(x=>x.scale===p.scale),filtro=candidato.ratio>=.65;
 const escolhido=filtro?candidato:n;
 const oracle=opts.filter(x=>x.ratio>=.65).sort((a,b)=>a.custo-b.custo)[0];
 assert(oracle.custo<=n.custo+1e-10&&escolhido.ratio>=.65);
 rows.push({body,seed,p,absteve:p.status==='abster'||!filtro,n,c:escolhido,o:oracle,medidos:opts});
}
assert.equal(JSON.stringify(h.exportar()),snap);
assert.throws(()=>audit({...dados('humanoide',110,true),stance:[]}),/Contatos/);
const stress=cases.map((body,i)=>{const v=avaliar(dados(body,421+i,true,true));assert.notEqual(v[0].movimento,v[2].movimento);return {body,escalaNativa:v[0],limitada:v[2]};});
const medias=Object.fromEntries(['n','c','o'].map(k=>[k,Object.fromEntries(['custo','distanciaDoPisoMedia','deslizamentoMedio','pares','quadrosComCruzamento','ratio'].map(m=>[m,rows.reduce((s,r)=>s+r[k][m],0)/rows.length]))]));
console.log(JSON.stringify({schema:'anima-triagem-r07/1',train,reserve,familias:cases,rigClipsTreino:12,rigClipsReserva:8,abstencoes:rows.filter(r=>r.absteve).length,medias,stress,memoria:h.exportar(),rows},null,2));
