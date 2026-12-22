/* ÁGORA: priorização opt-in de experimentos de laboratório fictícios. */
'use strict';
const Engine=require('../systemic.js');
const clamp=x=>Math.min(1,Math.max(0,x));
const coords=c=>[c.banks/12,c.firms/90,c.shock/100,c.run/100,c.exposure/(c.exposure+c.capital),c.centralBank?1:0,c.shockTick/c.ticks,c.reserveRate/90];
const mean=v=>v.reduce((a,x)=>a+x,0)/v.length;
const distant=(x,y)=>mean(x.map((v,i)=>Math.abs(v-y[i])));
const iw=(k,n)=>{
 const z=1.96,p=k/n,a=z*z/n,centre=(p+a/2)/(1+a),eps=z*Math.sqrt((p*(1-p)+a/4)/n)/(1+a);
 return [clamp(centre-eps),clamp(centre+eps)];
};
function experimentar(raw,seeds){
 const c=Engine.config(raw);
 if(!Array.isArray(seeds)||seeds.length<2||seeds.length>64||new Set(seeds).size!==seeds.length||!seeds.every(s=>Number.isInteger(s)&&s>=0&&s<=4294967295))throw Error('Seeds independentes exigidas');
 const r=seeds.map(seed=>{
   const v=new Engine.Economy({...c,seed}).run();
   if(v.audit?.ok!==true||!Number.isInteger(v.summary?.banksFailed))throw Error('Ensaio sem auditoria nativa aprovada');
   return {seed,falhas:v.summary.banksFailed,evento:v.summary.banksFailed*2>=c.banks};
 });
 return {config:c,n:r.length,k:r.filter(z=>z.evento).length,auditorias:r.length,execucoes:r};
}
class ReplayAgora{
 #linhas=[];
 constructor({optIn=false}={}){this.optIn=optIn===true;}
 observar(c,seeds,id){
   if(!this.optIn)return false;
   if(typeof id!=='string'||!/^anel-[0-9-]{3,30}$/.test(id))throw Error('Identificador de laboratório inválido');
   if(this.#linhas.some(z=>z.id===id)||this.#linhas.length>=96)return false;
   const r=experimentar(c,seeds), {seed,...config}=r.config;
   if(this.#linhas.some(z=>Object.keys(config).every(k=>z.config[k]===config[k])))return false;
   this.#linhas.push({id,config,n:r.n,k:r.k,coords:coords(r.config)});
   return true;
 }
 estimar(raw,topologia='anel'){
   if(!this.optIn||topologia!=='anel')return {status:'abster',motivo:'opt-in ou topologia não suportada'};
   const c=Engine.config(raw),x=coords(c);
   const nbs=this.#linhas.filter(z=>z.config.centralBank===c.centralBank).map(z=>({...z,dist:distant(z.coords,x)})).sort((a,b)=>a.dist-b.dist||a.id.localeCompare(b.id)).slice(0,5);
   if(nbs.length<4||nbs.at(-1).dist>.18)return {status:'abster',motivo:'vizinhança de laboratório insuficiente'};
   const p=mean(nbs.map(z=>(z.k+1)/(z.n+2))),lo=Math.min(...nbs.map(z=>iw(z.k,z.n)[0])),hi=Math.max(...nbs.map(z=>iw(z.k,z.n)[1]));
   return {status:hi-lo>.80?'abster':'estimado',p,faixaReplay:[lo,hi],vizinhos:nbs.map(z=>z.id),motivo:hi-lo>.80?'vizinhos incompatíveis entre si':null};
 }
 proximo(candidatos){
   if(!Array.isArray(candidatos)||candidatos.length>100)throw Error('Lista de laboratório inválida');
   // Prioriza medir incerteza, não mudar os parâmetros da economia.
   const rows=candidatos.map((c,index)=>({index,...this.estimar(c)}));
   const q=rows.filter(x=>x.status==='estimado').sort((a,b)=>(b.faixaReplay[1]-b.faixaReplay[0])-(a.faixaReplay[1]-a.faixaReplay[0])||a.index-b.index)[0];
   return q?{status:'ensaio-ficticio-sugerido',index:q.index,prioridade:'incerteza de estimativa'}:{status:'abster'};
 }
 exportar(){return {schema:'agora-replay-sintetico/1',episodios:JSON.parse(JSON.stringify(this.#linhas)),arestas:this.#linhas.map(z=>({origem:z.id,destino:'evento-ficticio',peso:(z.k+1)/(z.n+2),suporte:z.n}))};}
}
module.exports={ReplayAgora,experimentar};
