import {validatePlannerRequest} from './planner-contract.mjs';
import {validatePerception} from './perception.mjs';
export const WSCHEMA='cromaveu.workflow/v1';
const uuid=s=>typeof s==='string'&&/^[a-f0-9-]{36}$/i.test(s);
const text=(s,n=300)=>typeof s==='string'&&s.length>0&&s.length<=n;
const sha=s=>typeof s==='string'&&/^[a-f0-9]{64}$/.test(s);
const fail=m=>{throw Error(m)};
const kinds=['text','number','boolean'];
const status=['draft','planned','candidate','validated','approved','applied','rejected','rolledback'];
const types=['route.add','route.link','route.remove','route.unlink','field.add','record.add','binding.apply','ux.add','ux.result','motion.config','prototype.visit','request.draft','request.plan','request.candidate','request.validate','request.approve','request.apply','request.reject','request.rollback','request.clarify','request.choose','perception.add'];
const blocked=/password|senha|secret|segredo|credential|credencial|api[_ -]?key|token[_ -]?api|cpf|cartao|cartão/i;
export function dataValue(type,v){return type==='text'?typeof v==='string'&&v.length<=500:type==='number'?typeof v==='number'&&Number.isFinite(v):type==='boolean'?typeof v==='boolean':false}
export function emptyWorkflow(projectId){return {schema:WSCHEMA,projectId,routes:[],links:[],fields:[],records:[],bindings:[],ux:[],motion:{duration:6,prototypeRoute:null},requests:[],events:[],perceptions:[]}}
export function validateWorkflow(w,p){
 if(w===undefined)return;
 if(!w||w.schema!==WSCHEMA||w.projectId!==p.id)fail('Escopo de workflow inválido');
 for(let k of ['routes','links','fields','records','bindings','ux','requests','events'])if(!Array.isArray(w[k])||w[k].length>300)fail('Coleção inválida: '+k);
 for(let k of ['routes','links','fields','records','bindings','ux','requests','events']){let ids=w[k].map(x=>x.id);if(ids.some(x=>!uuid(x))||new Set(ids).size!==ids.length)fail('IDs duplicados em '+k)}
 const routes=new Set(w.routes.map(r=>r.id)), fields=new Map(w.fields.map(f=>[f.id,f]));
 if(w.routes.some(r=>!text(r.name,100)||typeof r.path!=='string'||!/^\/[a-zA-Z0-9_/-]{0,80}$/.test(r.path))||new Set(w.routes.map(r=>r.path)).size!==w.routes.length)fail('Rotas inválidas/duplicadas');
 if(w.links.some(e=>!routes.has(e.from)||!routes.has(e.to)||e.from===e.to||!text(e.label,100)))fail('Conexão inválida');
 if(w.fields.some(f=>!text(f.name,80)||blocked.test(f.name)||!kinds.includes(f.type))||new Set(w.fields.map(f=>f.name.toLowerCase())).size!==w.fields.length)fail('Campo inválido, duplicado ou sensível');
 const recIds=new Set(w.records.map(r=>r.id));
 for(let r of w.records){if(!r.values||typeof r.values!=='object'||Array.isArray(r.values)||Object.keys(r.values).some(k=>!fields.has(k)||!dataValue(fields.get(k).type,r.values[k])))fail('Registro inválido')}
 if(w.bindings.some(b=>!uuid(b.componentId)||!fields.has(b.fieldId)||!recIds.has(b.recordId)))fail('Vínculo inválido');
 if(w.ux.some(t=>!text(t.name,160)||!text(t.goal,500)||!['pending','pass','fail'].includes(t.result)||typeof t.note!=='string'||t.note.length>500))fail('Cenário inválido');
 if(!w.motion||!Number.isFinite(w.motion.duration)||w.motion.duration<2||w.motion.duration>20||(w.motion.prototypeRoute!==null&&!routes.has(w.motion.prototypeRoute)))fail('Motion inválido');
 for(let r of w.requests){if(!text(r.prompt,300)||!status.includes(r.status)||r.projectId!==p.id||typeof r.plan!=='string'||r.plan.length>200||!(r.baseDigest===null||sha(r.baseDigest))||!(r.variantId===null||p.variants.some(v=>v.id===r.variantId)))fail('Pedido inválido');if(r.status!=='draft'&&!sha(r.baseDigest))fail('Digest obrigatório');if(['candidate','validated','approved','applied','rejected'].includes(r.status)&&!r.variantId)fail('Variante ausente');if(['candidate','validated','approved'].includes(r.status)&&!p.variants.some(v=>v.id===r.variantId&&v.status==='pending'))fail('Candidata fora da fila auditada');if(r.status==='applied'&&!p.variants.some(v=>v.id===r.variantId&&v.status==='accepted'))fail('Aplicação sem aceite');if(r.status==='rejected'&&!r.planner&&!p.variants.some(v=>v.id===r.variantId&&v.status==='rejected'))fail('Rejeição sem decisão');validatePlannerRequest(r,p)}
 if(w.perceptions!==undefined){if(!Array.isArray(w.perceptions)||w.perceptions.length>100)fail('Percepções inválidas');let seen=new Set();for(let q of w.perceptions){if(!uuid(q.id)||q.projectId!==p.id||q.status!=='review-required'||seen.has(q.report.sourceSha256+'|'+q.report.engine))fail('Percepção fora do escopo ou repetida');validatePerception(q.report);seen.add(q.report.sourceSha256+'|'+q.report.engine)}}
 for(let e of w.events)if(e.projectId!==p.id||!types.includes(e.type)||!text(e.detail,500)||typeof e.time!=='string'||Number.isNaN(Date.parse(e.time)))fail('Evento inválido');
}
