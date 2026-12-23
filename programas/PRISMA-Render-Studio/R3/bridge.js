'use strict';
(function(){
function makeRequest(prisma,fixture,duration){return {schema:'prisma.local-render/1',plan:JSON.parse(JSON.stringify({fase:'R1-UI',draft:prisma.draft,queue:prisma.queue})),fixture,duration:Number(duration)};}
if(typeof module!=='undefined'&&module.exports){module.exports={makeRequest};return;}
const panel=document.getElementById('r3-panel'),token=document.querySelector('meta[name="prisma-token"]').content;
if(!panel||!token)return;
panel.innerHTML='<h2>R3 · Execução sintética real (CPU)</h2><p>Somente o rascunho atual de MP4 H.264, 720p, 24/30 FPS, CPU. A fila ilustrativa R1 não é executada. Sem arquivos pessoais ou GPU.</p><label>Fonte autoral <select id="r3-fixture"><option value="prism">Prisma animado</option><option value="orbit">Órbita cromática</option></select></label> <label>Duração <select id="r3-duration"><option>1</option><option>2</option><option>3</option></select> s</label> <button id="r3-preset">Preparar 720p CPU</button> <button class="primary" id="r3-submit">Executar rascunho atual</button><p id="r3-message" role="status"></p><div id="r3-jobs"></div>';
document.querySelector('.strip').textContent='R3 • Mesa R1 permanece rascunho; a bancada real abaixo usa apenas fixture autoral e FFmpeg CPU.';
const $=id=>document.getElementById(id),msg=x=>{$('r3-message').textContent=x;};
let pending=null,inFlight=false,refreshing=false;
async function api(path,method='GET',body){const r=await fetch(path,{method,headers:{'X-Prisma-Token':token,...(body?{'Content-Type':'application/json'}:{})},...(body?{body:JSON.stringify(body)}:{})});if(!r.ok){const e=await r.json();throw Error(e.error||('HTTP '+r.status));}return r;}
function action(label,fn){const b=document.createElement('button');b.textContent=label;b.onclick=async()=>{b.disabled=true;try{await fn();await refresh();}catch(e){msg(e.message);}finally{b.disabled=false;}};return b;}
async function refresh(){if(refreshing)return;refreshing=true;try{
 const {jobs}=await (await api('/api/jobs')).json();const list=$('r3-jobs');list.replaceChildren();
 for(const j of jobs){const div=document.createElement('div'),label=document.createElement('p'),pr=document.createElement('progress');
 div.style.marginBottom='12px';label.textContent=j.id+' | '+j.config.fixture+' '+j.config.seconds+'s | tentativa '+j.attempt+' | '+j.state+(j.error?' | '+j.error:'');pr.max=100;pr.value=j.progress;div.append(label,pr);
 if(['queued','running','cancelling'].includes(j.state))div.append(action('Cancelar',()=>api('/api/jobs/'+j.id+'/cancel','POST',{})));
 if(['error','cancelled'].includes(j.state)&&j.attempt<3)div.append(action('Repetir',()=>api('/api/jobs/'+j.id+'/retry','POST',{attempt:j.attempt})));
 if(j.receipt){const pre=document.createElement('pre');pre.textContent=JSON.stringify(j.receipt,null,2);div.append(pre,action('Baixar MP4 verificado',async()=>{const r=await api('/api/jobs/'+j.id+'/output'),url=URL.createObjectURL(await r.blob()),a=document.createElement('a');a.href=url;a.download='prisma-'+j.id+'.mp4';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}));}
 list.append(div);}
 }catch(e){msg('Fila indisponível: '+e.message);}finally{refreshing=false;}}
$('r3-preset').onclick=()=>{Object.assign(state.draft,{format:'MP4 (H.264)',resolution:'1280 × 720',fps:$('r3-fixture').value==='orbit'?'30':'24',quality:'80',engine:'CPU',cache:'E:/PRISMA/Cache',preset:'R3 sintético'});render(state.route);msg('Rascunho configurado; ainda não executado.');};
$('r3-submit').onclick=async()=>{if(inFlight)return;inFlight=true;$('r3-submit').disabled=true;try{
 const request=makeRequest(state,$('r3-fixture').value,$('r3-duration').value),canonical=JSON.stringify(request);
 if(!pending||pending.canonical!==canonical)pending={canonical,key:crypto.randomUUID().toLowerCase()};
 const response=await api('/api/jobs','POST',{idempotency_key:pending.key,request}),j=await response.json();
 pending=null;msg('Job aceito '+j.id+'; acompanhe a fila real.');await refresh();
 }catch(e){msg('Não aceito ou confirmação incerta: '+e.message+'; repetir o mesmo pedido reutiliza a chave.');}finally{inFlight=false;$('r3-submit').disabled=false;}};
refresh();setInterval(refresh,750);
})();

