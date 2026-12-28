// Academia transversal: progresso local por perfil e projeto, evidência de ações, não treino.
export const COURSE_VERSION='cromaveu.academy/v2';
const step=(title,desk,kind,hint,check)=>({title,desk,kind,hint,check});
const added=(b,a,key)=>{const prev=new Set((b||[]).map(x=>x.id));return(a||[]).filter(x=>!prev.has(x.id))};
const items=p=>p.screen.items, wf=p=>p.workflow||{}, changed=(b,a,key)=>a[key]!==b[key];
const freshShape=(type)=>(b,a)=>added(items(b),items(a)).find(x=>x.type===type)?.id;
const lastEvent=(b,a,type)=>added(wf(b).events,wf(a).events).find(x=>x.type===type)?.id;
const geom=(b,a)=>items(a).find(x=>{let old=items(b).find(y=>y.id===x.id);return old&&['x','y','w','h'].some(k=>changed(old,x,k))})?.id;
const refActivity=(type)=>(_b,_a,_ctx,event)=>event?.type===type&&typeof event.receipt==='string'&&event.receipt.length>0?event.receipt:null;
export const TRACKS=[
 {id:'fundamentos',name:'Fundamentos',desc:'Crie duas camadas editáveis e pratique a alteração de coordenadas.',steps:[
  step('Crie um retângulo',2,'project','Na barra de ferramentas, escolha Retângulo. Uma camada nova deve surgir no canvas.',freshShape('rect')),
  step('Crie uma camada de texto',2,'project','Use Texto na faixa de ferramentas; o novo texto deve fazer parte do projeto.',freshShape('text')),
  step('Edite a geometria de uma camada',3,'project','Selecione e arraste pelo canvas, ou altere x/y/w/h em Geometria e estilo.',geom)]},
 {id:'tokens',name:'Camadas e tokens',desc:'Entenda estilo reutilizável sem alterar a marca protegida.',steps:[
  step('Edite um token não bloqueado',4,'project','Abra Tokens no inspetor. Mude Acento, Ênfase, Suporte ou Texto, não os bloqueados.',(b,a)=>Object.keys(a.tokens).find(k=>!a.locked.includes(k)&&b.tokens[k]!==a.tokens[k]&&a.locked.every(t=>b.tokens[t]===a.tokens[t]))),
  step('Atribua outro token a uma camada',4,'project','Selecione uma forma, abra Geometria e estilo e escolha Token diferente.',(b,a)=>items(a).find(x=>{let old=items(b).find(y=>y.id===x.id);return old&&old.token!==x.token})?.id)]},
 {id:'wireframe',name:'Wireframe e composição responsiva',desc:'Organize elementos e examine a adaptação de três dispositivos.',steps:[
  step('Crie uma elipse no wireframe',2,'project','Use Elipse no rail do canvas. É uma forma editável, não uma imagem.',freshShape('ellipse')),
  step('Ajuste uma camada na composição',3,'project','Arraste ou use coordenadas; a geometria deve mudar no projeto.',geom),
  step('Examine a prévia Tablet',3,'ui','Na coluna Camadas, clique Tablet. O artboard é editável, inicialmente vinculado ao Desktop.',refActivity('preview-tablet')),
  step('Examine a prévia Mobile',3,'ui','Clique Mobile na coluna de camadas para verificar o artboard editável.',refActivity('preview-mobile'))]},
 {id:'layout',name:'Layout e estrutura',desc:'Alinhe componentes e aplique organização reutilizável.',steps:[
  step('Adicione uma forma ao layout',5,'project','Crie um retângulo com o rail da bancada Layout.',freshShape('rect')),
  step('Aplique Auto layout com mudança efetiva',5,'project','Com duas ou mais formas, defina direção, alinhamento e espaçamentos; Ações rápidas → Aplicar auto layout.',(b,a,ctx)=>ctx.source==='arrange'?geom(b,a):null)]},
 {id:'dados',name:'Dados interativos',desc:'Modele um registro fictício e ligue-o ao texto.',steps:[
  step('Crie um campo tipado',6,'project','Nomeie um campo de exemplo. Evite dados pessoais ou reais.',(b,a)=>lastEvent(b,a,'field.add')),
  step('Crie um registro de exemplo',6,'project','Preencha os campos existentes com dados sintéticos.',(b,a)=>lastEvent(b,a,'record.add')),
  step('Vincule campo e registro a um texto',6,'project','Escolha uma camada de texto, campo e registro e execute o vínculo.',(b,a)=>lastEvent(b,a,'binding.apply'))]},
 {id:'motion',name:'Protótipo e motion',desc:'Construa uma rota navegável e ajuste a duração.',steps:[
  step('Crie a primeira rota',1,'project','Na Cartografia UX, crie uma rota local, por exemplo /inicio.',(b,a)=>lastEvent(b,a,'route.add')),
  step('Crie outra rota',1,'project','Adicione /detalhe ou outra rota local diferente.',(b,a)=>lastEvent(b,a,'route.add')),
  step('Conecte as rotas',1,'project','Escolha origem, destino e ação de navegação.',(b,a)=>lastEvent(b,a,'route.link')),
  step('Simule uma rota cadastrada',8,'project','No simulador de navegação, escolha uma rota.',(b,a)=>lastEvent(b,a,'prototype.visit')),
  step('Defina uma duração diferente',8,'project','Ajuste duração local em segundos, diferente da atual. Esta é prévia, não renderização.',(b,a)=>wf(b).motion?.duration!==wf(a).motion?.duration?lastEvent(b,a,'motion.config'):null)]},
 {id:'validacao',name:'Pesquisa e validação',desc:'Aprenda a registrar evidência humana sem inventar resultados.',steps:[
  step('Cadastre um cenário UX',9,'project','Defina uma tarefa e um objetivo fictícios.',(b,a)=>lastEvent(b,a,'ux.add')),
  step('Registre o resultado real do cenário',9,'project','Marque passou ou falhou e anote evidência observada. Ambos são válidos como aprendizagem.',(b,a)=>lastEvent(b,a,'ux.result')),
  step('Inspecione a homologação',10,'ui','Abra Validação e confira os gates; eles podem reprovar e isso não encerra a aula.',refActivity('gates-viewed'))]},
 {id:'qualidade',name:'Qualidade e entrega',desc:'Gere receita local, registre uma decisão e exporte.',steps:[
  step('Gere candidata Q1 de textura',13,'ui','Na Qualidade visual, escolha um perfil e Gerar candidata de textura. Aceite somente receita real, não abstenção.',refActivity('quality-candidate')),
  step('Registre sua decisão de qualidade',13,'ui','Aceite ou rejeite a receita da amostra; nenhuma ação é aplicada ao projeto.',refActivity('quality-feedback')),
  step('Exporte projeto ou SVG',11,'ui','Use Exportar projeto JSON ou Exportar SVG; a ação cria arquivo local copiável.',refActivity('export') )]}
];
export const findTrack=id=>TRACKS.find(t=>t.id===id);
export function newState(profile,project){return{schema:COURSE_VERSION,profile,project,active:null,tracks:{}}}
export function start(state,id){if(!findTrack(id))throw Error('Trilha inválida');let s=structuredClone(state);s.active=id;s.tracks[id]??={done:[],hints:0,reflections:[]};return s}
export function stepNow(state){let t=findTrack(state.active),r=t&&state.tracks[t.id];return t&&r?t.steps[r.done.length]||null:null}
export function progress(state,id){let t=findTrack(id),r=state.tracks[id];return {done:r?.done.length||0,total:t.steps.length,completed:(r?.done.length||0)===t.steps.length,hints:r?.hints||0}}
export function observe(state,before,after,ctx,event=null){let s=stepNow(state);if(!s||state.project!==before?.id||after?.id!==before.id||s.desk!==ctx.desk||ctx.mode!=='manual'||['auto','demo','undo','redo'].includes(ctx.source)||s.kind!==(event?'ui':'project'))return state;let receipt=s.check(before,after,ctx,event);if(!receipt)return state;let n=structuredClone(state),r=n.tracks[n.active];if(r.done.some(x=>x.receipt===receipt&&x.step===r.done.length))return state;r.done.push({step:r.done.length,kind:s.kind,receipt:String(receipt).slice(0,128),time:new Date().toISOString(),desk:s.desk});return n}
export function hint(state){let n=structuredClone(state);if(n.active&&n.tracks[n.active])n.tracks[n.active].hints++;return n}
export function reflect(state,id,rating,note){if(!findTrack(id)||!state.tracks[id]||!Number.isInteger(rating)||rating<1||rating>5||typeof note!=='string'||note.length>300)throw Error('Feedback inválido');let n=structuredClone(state);n.tracks[id].reflections.push({rating,note,time:new Date().toISOString()});n.tracks[id].reflections=n.tracks[id].reflections.slice(-40);return n}
const safeId=x=>typeof x==='string'&&/^[a-f0-9-]{36}$/i.test(x);
export function learner(storage){let id=storage.getItem('cv-academy-learner/v2');if(!safeId(id)){id=crypto.randomUUID();storage.setItem('cv-academy-learner/v2',id)}return id}
export function read(storage,project){let profile=learner(storage),key='cv-academy/v2:'+profile+':'+project;try{let s=JSON.parse(storage.getItem(key));if(s?.schema===COURSE_VERSION&&s.profile===profile&&s.project===project&&s.tracks&&typeof s.tracks==='object'&&Object.keys(s.tracks).every(k=>findTrack(k)&&Array.isArray(s.tracks[k]?.done)&&s.tracks[k].done.length<=findTrack(k).steps.length&&Array.isArray(s.tracks[k].reflections)&&Number.isInteger(s.tracks[k].hints)))return s}catch{}return newState(profile,project)}
export function save(storage,state){storage.setItem('cv-academy/v2:'+state.profile+':'+state.project,JSON.stringify(state));return state}
