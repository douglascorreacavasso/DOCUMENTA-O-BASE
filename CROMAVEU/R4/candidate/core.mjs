import {validateData,validateDataAudit,reconcileData,dataAudit,resolveDataShape,resolveDataScreen,dataGraph,dataGates} from './data-contract.mjs';
import {validateFlow,validateFlowAudit,flowGraph,flowGates} from './flow-contract.mjs';
import {validateProposal,PROPOSAL_SCHEMA} from './planner-contract.mjs';
import {emptyResponsive} from './responsive-contract.mjs';
import {validateResponsive,validateResponsiveAudit,reconcileResponsive,respAudit,graphResponsive} from './responsive-contract.mjs';
import {validateLibrary,validateAudit,reconcile,audit,libraryGraph} from './component-contract.mjs';
import {assetNames,assetMarkup} from './glyphs.mjs';
import {validateWorkflow} from './workflow-contract.mjs';
export const SCHEMA='cromaveu.project/v1';
export const desks=['Projetos / Referências','Arquitetura da Informação','Wireframe','Ateliê Visual','Sistema de Design','Layout / Estrutura','Dados Interativos','Variações Criativas','Prototipagem / Motion','Pesquisa de Experiência','Homologação','Entrega'];
export const pulses=['Observação','Classificação','Necessidade','Memória','Planejamento','Criação','Comparação','Validação','Metacognição','Consolidação'];
const id=()=>globalThis.crypto.randomUUID();
const clone=x=>structuredClone(x);
const die=t=>{throw Error(t)};
const str=(s,n=200)=>typeof s==='string'&&s.trim().length>0&&s.length<=n;
const color=s=>typeof s==='string'&&/^#[0-9a-f]{6}$/i.test(s);
const tokenKeys=Object.keys({surface:0,primary:0,accent:0,warm:0,success:0,ink:0});const validTokens=t=>t&&tokenKeys.every(k=>Object.hasOwn(t,k))&&Object.keys(t).every(k=>tokenKeys.includes(k)||['textPrimary','textSecondary'].includes(k))&&Object.values(t).every(color);
const validStyle=a=>(a.fill===undefined||color(a.fill))&&(a.stroke===undefined||color(a.stroke))&&(a.strokeWidth===undefined||Number.isFinite(a.strokeWidth)&&a.strokeWidth>=0&&a.strokeWidth<=15)&&(a.fontSize===undefined||Number.isFinite(a.fontSize)&&a.fontSize>=6&&a.fontSize<=72)&&(a.fontWeight===undefined||[400,500,600,700].includes(a.fontWeight))&&(a.asset===undefined||assetNames.includes(a.asset))&&(a.hiddenDesktop===undefined||typeof a.hiddenDesktop==='boolean')&&(a.role===undefined||typeof a.role==='string'&&/^[a-zA-Z0-9_-]{1,64}$/.test(a.role));
const uuid=s=>typeof s==='string'&&/^[a-f0-9-]{36}$/i.test(s);
export const tokens={surface:'#100C22',primary:'#826BFF',accent:'#F05EA8',warm:'#FFB18E',success:'#55E1CF',ink:'#F7F4FF'};
export function shape(type,x=90,y=100,extra={}){
 return {id:id(),type,x,y,w:type==='text'?180:150,h:type==='text'?42:80,token:type==='text'?'ink':'primary',text:type==='text'?'Texto':'',radius:16,...extra};
}
export function createProject(client,name){
 if(!str(client)||!str(name))die('Cliente e projeto obrigatórios');
 let p={schema:SCHEMA,id:id(),client,name,tokens:clone(tokens),locked:['surface','primary'],requirements:[{id:id(),text:'Preservar identidade visual e conteúdo aprovado.'}],screen:{id:id(),name:'Tela inicial',width:720,height:480,items:[]},history:[],future:[],variants:[],experience:[],receipts:[],academy:{manual:false,step:0}};
 validate(p);return p;
}
function screen(s,t){
 if(!s||!uuid(s.id)||!str(s.name)||s.width!==720||![480,640].includes(s.height)||!Array.isArray(s.items)||s.items.length>300)die('Tela inválida');
 const ids=new Set();
 for(const a of s.items){
 if(!uuid(a.id)||ids.has(a.id)||!['rect','ellipse','text'].includes(a.type)||!Object.hasOwn(t,a.token)||typeof a.text!=='string'||a.text.length>500||![a.x,a.y,a.w,a.h,a.radius].every(Number.isFinite)||a.x<0||a.y<0||a.w<10||a.h<10||a.x+a.w>s.width||a.y+a.h>s.height||a.radius<0||a.radius>100||!validStyle(a))die('Componente inválido');ids.add(a.id);
 }
}
export function validate(p){
 if(!p||p.schema!==SCHEMA||!uuid(p.id)||!str(p.client)||!str(p.name)||!validTokens(p.tokens))die('Projeto inválido');
 if(!Array.isArray(p.locked)||JSON.stringify(p.locked)!==JSON.stringify(['surface','primary'])||!Array.isArray(p.requirements)||!p.requirements.every(r=>uuid(r.id)&&str(r.text,1000)))die('Contrato de identidade inválido');
 screen(p.screen,p.tokens);validateLibrary(p);validateAudit(p);validateResponsive(p);validateResponsiveAudit(p);validateFlow(p);validateFlowAudit(p);validateData(p);validateDataAudit(p);
 for(const k of ['history','future','variants','experience','receipts'])if(!Array.isArray(p[k])||p[k].length>300)die('Histórico inválido: '+k);
 for(const x of [...p.history,...p.future]){screen(x.screen,x.tokens);if(!validTokens(x.tokens))die('Snapshot inválido');validateLibrary({id:p.id,screen:x.screen,tokens:x.tokens,componentLibrary:x.componentLibrary});validateResponsive({id:p.id,screen:x.screen,tokens:x.tokens,responsive:x.responsive});validateData({id:p.id,screen:x.screen,tokens:x.tokens,dataStudio:x.dataStudio})}
 for(const v of p.variants){if(!uuid(v.id)||v.projectId!==p.id||!str(v.request,300)||!['pending','accepted','rejected','superseded'].includes(v.status))die('Variante inválida');screen(v.screen,p.tokens);validateProposal(v,p)}
 for(const exp of p.experience)if(exp.projectId!==p.id||exp.client!==p.client||!p.variants.some(v=>v.id===exp.variantId)||!['accepted','rejected'].includes(exp.result))die('Experiência cruzada ou inválida');
 for(const r of p.receipts)if(r.projectId!==p.id||!p.variants.some(v=>v.id===r.variantId)||!Array.isArray(r.steps)||r.steps.length!==10||r.steps.some((s,i)=>s.pulse!==pulses[i]||!str(s.detail,500)))die('Pulso inválido');
 if(!p.academy||typeof p.academy.manual!=='boolean'||!Number.isInteger(p.academy.step)||p.academy.step<0||p.academy.step>3)die('Aula inválida');
 validateWorkflow(p.workflow,p); return p;
}
function snap(p){return {screen:clone(p.screen),tokens:clone(p.tokens),...(p.componentLibrary?{componentLibrary:clone(p.componentLibrary)}:{}),...(p.responsive?{responsive:clone(p.responsive)}:{}),...(p.dataStudio?{dataStudio:clone(p.dataStudio)}:{})}}
function restore(n,s){let changed=JSON.stringify(n.componentLibrary||null)!==JSON.stringify(s.componentLibrary||null),responsive=JSON.stringify(n.responsive||null)!==JSON.stringify(s.responsive||null),data=JSON.stringify(n.dataStudio||null)!==JSON.stringify(s.dataStudio||null);if(!s.componentLibrary)delete n.componentLibrary;if(!s.responsive)delete n.responsive;if(!s.dataStudio)delete n.dataStudio;Object.assign(n,s);return{changed,responsive,data}}
export function change(p,fn,manual=false,componentMutation=false,responsiveMutation=false,dataMutation=false){
 const n=clone(p);n.history.push(snap(p));n.history=n.history.slice(-100);n.future=[];fn(n);if(!componentMutation)reconcile(p,n);if(!responsiveMutation)reconcileResponsive(p,n);if(!dataMutation)reconcileData(p,n,manual&&!componentMutation);if(n.componentLibrary||n.responsive||n.dataStudio)while(n.history.length>1&&JSON.stringify(n.history).length>2200000)n.history.shift();
 if(manual){n.academy.manual=true;lesson(n)}
 return validate(n);
}
export function undo(p){if(!p.history.length)return p;const n=clone(p);n.future.unshift(snap(p));let r=restore(n,n.history.pop());if(r.changed)audit(n,'history.undo');if(r.responsive)respAudit(n,'history.undo');if(r.data)dataAudit(n,'history.undo');lesson(n);return validate(n)}
export function redo(p){if(!p.future.length)return p;const n=clone(p);n.history.push(snap(p));let r=restore(n,n.future.shift());if(r.changed)audit(n,'history.redo');if(r.responsive)respAudit(n,'history.redo');if(r.data)dataAudit(n,'history.redo');lesson(n);return validate(n)}
export function add(p,type){return change(p,n=>n.screen.items.push(shape(type,40+(n.screen.items.length%3)*180,60+Math.floor(n.screen.items.length%6/3)*100)),true)}
export function edit(p,itemId,patch){return change(p,n=>{const a=n.screen.items.find(x=>x.id===itemId);if(!a)die('Componente inexistente');for(const k of ['x','y','w','h','radius','token','text','fill','stroke','strokeWidth','fontSize','fontWeight'])if(Object.hasOwn(patch,k))a[k]=patch[k]},true)}
export function remove(p,itemId){return change(p,n=>{if(!n.screen.items.some(x=>x.id===itemId))die('Componente inexistente');n.screen.items=n.screen.items.filter(x=>x.id!==itemId)},true)}
export function setToken(p,k,v){if(p.locked.includes(k)||!Object.hasOwn(p.tokens,k)||!color(v))die('Token protegido ou inválido');return change(p,n=>n.tokens[k]=v,true)}
function lesson(p){
 // Evidence from actual editable geometry after a manual action; demo never passes.
 const r=p.screen.items.find(x=>x.type==='rect'&&x.w>=160&&x.h>=70&&x.x>=20);
 const t=p.screen.items.find(x=>x.type==='text'&&x.text.trim()!=='Texto'&&x.text.trim().length>=3);
 p.academy.step=!p.academy.manual?0:!r?0:!t?1:(t.x>=r.x&&t.x+t.w<=r.x+r.w&&t.y>=r.y&&t.y+t.h<=r.y+r.h)?3:2;
}
export function generate(p,request){
 if(!str(request,300))die('Pedido vazio ou grande demais');
 let q=request.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 let s=clone(p.screen), kind;
 if(/melhor|organiza|refaz|reorganiza/.test(q)){
 if(!s.items.length)die('Adicione elementos antes de melhorar.');
 kind='layout'; const cols=3,w=205; if(s.items.length>12)die('MVP reorganiza até 12 elementos.');
 s.items=s.items.map((a,i)=>({...a,x:24+(i%cols)*230,y:28+Math.floor(i/cols)*112,w:Math.min(a.w,w),h:Math.min(a.h,94)}));
 }else if(/cria|nova|zero/.test(q)&&/login|cadastro/.test(q)){
 kind='login';s.items=[shape('rect',185,56,{w:350,h:360,token:'primary'}),shape('text',235,85,{w:255,text:'Bem-vindo'}),shape('rect',235,163,{w:250,h:44,token:'surface'}),shape('text',245,164,{w:230,h:40,text:'E-mail'}),shape('rect',235,222,{w:250,h:44,token:'surface'}),shape('text',245,223,{w:230,h:40,text:'Senha'}),shape('rect',235,296,{w:250,h:58,token:'success'}),shape('text',250,305,{w:210,h:42,text:'Entrar',token:'surface'})];
 }else if(/cria|nova|zero/.test(q)&&/painel|dashboard|produt|lista/.test(q)){
 kind='painel';s.items=[shape('text',24,25,{w:540,h:46,text:'Painel do projeto'}),...Array.from({length:6},(_,i)=>shape('rect',24+(i%3)*230,100+Math.floor(i/3)*155,{w:210,h:135,token:i%2?'accent':'primary'}))];
 }else die('Pedido não reconhecido. Experimente “Criar tela de login”, “Criar painel” ou “Melhorar layout”.');
 screen(s,p.tokens);
 const v={id:id(),projectId:p.id,request,kind,status:'pending',screen:s,base:JSON.stringify(snap(p)),baseRequirements:JSON.stringify(p.requirements)};
 const n=clone(p);n.variants.push(v); const same=p.experience.filter(e=>e.kind===kind);const accepted=same.filter(e=>e.result==='accepted').length;
 n.receipts.push({projectId:p.id,variantId:v.id,steps:pulses.map((pulse,i)=>({pulse,detail:[request,'Intenção classificada: '+kind,'Preservar requisitos, tokens bloqueados e origem.','Experiências locais: '+same.length+'; aprovações: '+accepted,'Aplicar modelo de layout '+kind,'Componentes produzidos: '+s.items.length,'Tela original intacta; variante separada.','Geometria e tokens validáveis.','Motor por regras; revisão humana obrigatória.','Variante aguardando decisão.'][i]}))});
 return validate(n);
}

function applyPlannerState(before,n,v){n.screen=clone(v.screen);reconcile(before,n);reconcileResponsive(before,n);reconcileData(before,n,false);for(let i of v.planner.componentInstances){if(!n.componentLibrary)die('Mestre de origem não disponível');n.componentLibrary.instances.push(clone(i));audit(n,'instance.insert',{masterId:i.masterId,variantId:i.variantId,instanceId:i.id,revision:i.revision})}if(v.planner.deviceOverrides){n.responsive??=emptyResponsive(n);for(let d of ['tablet','mobile']){let q=n.responsive.devices[d],list=v.planner.deviceOverrides[d];for(let o of list){q.overrides=q.overrides.filter(x=>x.key!==o.key);q.overrides.push(clone(o));q.hidden=q.hidden.filter(x=>x!==o.key)}respAudit(n,'device.edit',d)}}return n}
export function plannerPreview(p,variantId){let v=p.variants.find(x=>x.id===variantId);if(!v?.planner)die('Proposta não disponível');if(v.base!==JSON.stringify(snap(p))||v.baseRequirements!==JSON.stringify(p.requirements))die('Base alterada; gere novo pedido.');let n=clone(p);applyPlannerState(p,n,v);return validate(n)}
export function appendPlannerCandidates(p,requestId,prompt,proposals){if(!uuid(requestId)||!str(prompt,300)||!Array.isArray(proposals)||proposals.length<2||proposals.length>3)die('Propostas inválidas');let n=clone(p),accepted=[];for(let a of proposals){let v={id:id(),projectId:p.id,request:prompt,kind:a.kind,status:'pending',screen:clone(a.screen),base:JSON.stringify(snap(p)),baseRequirements:JSON.stringify(p.requirements),planner:{schema:PROPOSAL_SCHEMA,requestId,alternative:clone(a.alternative),deviceOverrides:clone(a.deviceOverrides),componentInstances:clone(a.componentInstances)}};try{screen(v.screen,p.tokens);validateProposal(v,p);let probe=clone(p);applyPlannerState(p,probe,v);validate(probe);accepted.push(v)}catch(e){continue}}if(accepted.length<2)die('Menos de duas propostas passam os contratos de tela, artboards e componentes; ajuste o pedido.');for(let v of accepted){n.variants.push(v);let a=v.planner.alternative;n.receipts.push({projectId:n.id,variantId:v.id,steps:pulses.map((pulse,i)=>({pulse,detail:[prompt,'Classificação local: '+v.kind,'Preservar tokens/requisitos e escopo do projeto.','Feedback local explícito: '+a.feedback.samples+' amostras.','Composição '+a.label,'Camadas reais: '+v.screen.items.length,'Base intacta; diff '+JSON.stringify(a.diff),'Contratos desktop/responsivo/componente validados.','Regras locais, sem IA externa; seleção humana obrigatória.','Alternativa aguardando decisão.'][i]}))})}return{project:validate(n),ids:accepted.map(x=>x.id)}}
export function decide(p,variantId,result){
 const v=p.variants.find(x=>x.id===variantId);if(!v||v.status!=='pending'||!['accepted','rejected'].includes(result))die('Decisão inválida');
 if(result==='accepted'&&(v.base!==JSON.stringify(snap(p))||v.baseRequirements!==JSON.stringify(p.requirements)))die('Base alterada; gere outra variante antes de aplicar.');
 const n=result==='accepted'?(v.planner?change(p,n=>applyPlannerState(p,n,v),false,true,true,true):change(p,n=>n.screen=clone(v.screen))):clone(p);n.variants.find(x=>x.id===variantId).status=result;n.experience.push({projectId:n.id,client:n.client,variantId,result,kind:v.kind});return validate(n);
}
export function graph(p){
 const lib=libraryGraph(p),resp=graphResponsive(p),flow=flowGraph(p),data=dataGraph(p);const w=p.workflow;const extra=w?[...w.routes.map(r=>r.id),...w.fields.map(f=>f.id),...w.ux.map(t=>t.id)]:[];const extraEdges=w?[...w.routes.map(r=>({from:p.id,to:r.id,type:'route'})),...w.links.map(e=>({from:e.from,to:e.to,type:'navigation'})),...w.fields.map(f=>({from:p.id,to:f.id,type:'field'})),...w.ux.map(t=>({from:p.id,to:t.id,type:'test'}))]:[];
 return {semantic:{nodes:[p.id,p.screen.id,...p.requirements.map(r=>r.id),...p.screen.items.map(a=>a.id),...Object.keys(p.tokens).map(t=>'token:'+t),...extra,...lib.nodes,...resp.nodes,...flow.nodes,...data.nodes],edges:[...data.edges,...flow.edges,...resp.edges,...lib.edges,...extraEdges,{from:p.id,to:p.screen.id,type:'contains'},...p.requirements.map(r=>({from:p.id,to:r.id,type:'requires'})),...p.screen.items.flatMap(a=>[{from:p.screen.id,to:a.id,type:'contains'},{from:a.id,to:'token:'+a.token,type:'styled_by'}])]},experience:{nodes:p.experience.map(e=>({variantId:e.variantId,result:e.result})),edges:p.experience.map(e=>({from:e.variantId,to:e.result,type:'feedback'}))},provenance:{nodes:p.variants.map(v=>({id:v.id,status:v.status,kind:v.kind})),edges:p.variants.map(v=>({from:p.screen.id,to:v.id,type:'derived'}))}};
}
export function gates(p){validate(p);return [{label:'Contrato estrutural',pass:true},{label:'Identidade preservada',pass:p.locked.every(k=>color(p.tokens[k]))},{label:'Tela possui componentes',pass:p.screen.items.length>0},{label:'Texto com conteúdo explícito',pass:resolveDataScreen(p).items.filter(x=>x.type==='text'&&!x.hiddenDesktop).every(x=>x.text.trim()&&x.text!=='Texto')},{label:'Experiência isolada',pass:p.experience.every(x=>x.projectId===p.id&&x.client===p.client)},...(p.componentLibrary?[{label:'Biblioteca de componentes vinculada e isolada',pass:true}]:[]),...(p.responsive?[{label:'Artboards independentes e regras validados',pass:true}]:[]),...(p.flowStudio?flowGates(p):[]),...(p.dataStudio?dataGates(p):[])]}
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
export function renderShape(a,t,prefix='d'){
 if(a.hiddenDesktop)return '<g visibility="hidden"></g>';
 const fill=a.fill||t[a.token],stroke=a.stroke?' stroke="'+a.stroke+'" stroke-width="'+(a.strokeWidth??1)+'"':'';
 if(a.asset)return '<g transform="translate('+a.x+' '+a.y+') scale('+a.w/100+' '+a.h/100+')">'+assetMarkup(a.asset,prefix+a.id.replaceAll('-',''),fill)+'</g>';
 if(a.type==='ellipse')return '<ellipse cx="'+(a.x+a.w/2)+'" cy="'+(a.y+a.h/2)+'" rx="'+a.w/2+'" ry="'+a.h/2+'" fill="'+fill+'"'+stroke+'/>';
 if(a.type==='text')return '<text x="'+a.x+'" y="'+(a.y+Math.min(a.h-3,(a.fontSize??18)*1.25))+'" font-family="Segoe UI,Arial,sans-serif" font-size="'+(a.fontSize??18)+'" font-weight="'+(a.fontWeight??400)+'" fill="'+fill+'">'+esc(a.text)+'</text>';
 return '<rect x="'+a.x+'" y="'+a.y+'" width="'+a.w+'" height="'+a.h+'" rx="'+a.radius+'" fill="'+fill+'"'+stroke+'/>';
}
export function svg(p,s=p.screen){
 validate(p);screen(s,p.tokens);
 return '<svg xmlns="http://www.w3.org/2000/svg" width="'+s.width+'" height="'+s.height+'" viewBox="0 0 '+s.width+' '+s.height+'"><rect width="'+s.width+'" height="'+s.height+'" fill="'+p.tokens.surface+'"/>'+s.items.map(a=>renderShape(resolveDataShape(p,a),p.tokens,'d')).join('')+'</svg>';
}
export function save(storage,p){validate(p);storage.setItem('cv:'+p.id,JSON.stringify(p))}
export function load(storage,projectId){if(!uuid(projectId))die('ID inválido');const raw=storage.getItem('cv:'+projectId);if(!raw)die('Projeto inexistente');const p=validate(JSON.parse(raw));if(p.id!==projectId)die('ID divergente');return p}
export function importJSON(raw){if(typeof raw!=='string'||raw.length>5_000_000)die('Arquivo inválido ou maior que 5 MB');return validate(JSON.parse(raw))}

export {screen as validateScreen};
