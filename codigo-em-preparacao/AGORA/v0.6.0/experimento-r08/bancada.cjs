'use strict';
const assert=require('node:assert/strict');
const {ReplayAgora,experimentar}=require('./triagem-agora.cjs');
const E=require('../systemic.js');
const models=new ReplayAgora({optIn:true}),off=new ReplayAgora();
const treino=[],holdout=[],cbs=[true,false];
const seedRange=(a,n)=>Array.from({length:n},(_,i)=>a+i*113);
for (const banks of [3,4,5,6,7])for(const cb of cbs)for(const [shock,run] of [[8,12],[38,24],[72,48]])for(const capital of [300,1050,2200])
 treino.push({banks,firms:banks*5,shock,run,centralBank:cb,capital,exposure:900});
for(const banks of [8,10,12])for(const cb of cbs)for(const [shock,run] of [[23,32],[58,17],[88,82]])for(const capital of [600,1300])
 holdout.push({banks,firms:banks*5,shock,run,centralBank:cb,capital,exposure:900});
assert(treino.every(a=>holdout.every(b=>b.banks!==a.banks&&b.shock!==a.shock)));
const seedsT=seedRange(2100,8),seedP=seedRange(12200,4),seedH=seedRange(34100,12);
assert(new Set([...seedsT,...seedP,...seedH]).size===24);
for(const [i,c] of treino.entries())assert(models.observar(c,seedsT,'anel-'+c.banks+'-'+i));
assert(!models.observar(treino[0],seedsT,'anel-3-0'));assert(!models.observar(treino[0],seedsT,'anel-3-999'));
assert(!off.observar(treino[0],seedsT,'anel-3-0'));assert.equal(off.estimar(treino[0]).status,'abster');
assert.equal(models.estimar(holdout[0],'estrela').status,'abster');
assert.throws(()=>experimentar(treino[0],[1,1]),/independentes/);
const warm=E.compare({seed:56,ticks:30,banks:4,firms:24,capital:999});
assert(warm.with.audit.ok&&warm.without.audit.ok);assert(warm.with.edges.every(e=>e.creditor===(e.debtor+1)%4||e.amount===0));
const snapshot=JSON.stringify(models.exportar()), rows=[];
for(const c of holdout){
 const p=models.estimar(c),baseline=experimentar(c,seedP),verdade=experimentar(c,seedH),observado=verdade.k/verdade.n;
 const pilot=(baseline.k+1)/(baseline.n+2);
 rows.push({c,std:{n:verdade.n,k:verdade.k},baseline:pilot,candidato:p,observado,estimativa:p.status==='estimado'?p.p:pilot});
}
assert.equal(JSON.stringify(models.exportar()),snapshot);
const totalBrier=k=>rows.reduce((s,r)=>{
 const p=r[k];return s+(r.std.k*(1-p)**2+(r.std.n-r.std.k)*p*p)/r.std.n;
},0)/rows.length;
const cobertura=rows.filter(r=>r.candidato.status==='estimado'),contidos=cobertura.filter(r=>r.observado>=r.candidato.faixaReplay[0]&&r.observado<=r.candidato.faixaReplay[1]).length;
const next=models.proximo(holdout);
if(next.status==='ensaio-ficticio-sugerido'){assert.equal(rows[next.index].candidato.status,'estimado');}
const result={schema:'agora-r08-experimento/1',treino:treino.length,holdout:holdout.length,seedsT,seedP,seedH,
 auditorias:8*treino.length+16*holdout.length+2,gruposEstimados:cobertura.length,abstencoes:rows.length-cobertura.length,faixaContidos:contidos,
 brierNativoPiloto:totalBrier('baseline'),brierCandidatoComFallback:totalBrier('estimativa'),positivosReserva:rows.reduce((s,r)=>s+r.std.k,0),
 execucoesSimuladorReserva:rows.length*12,numeroPilotosControle:rows.length*4,numeroPilotosCandidato:(rows.length-cobertura.length)*4,
 next,memoria:{episodios:models.exportar().episodios.length,arestas:models.exportar().arestas.length},rows};
console.log(JSON.stringify(result,null,2));
