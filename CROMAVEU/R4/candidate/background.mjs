import {TRAJECTORIES as T} from './trajectory-data.mjs';
export const DESK_SPEEDS=Object.fromEntries(Object.keys(T.states).filter(n=>n!=='analysis').map(n=>[n,1]));
export const DESK_PATHS=T.states;
const states=['reference','idle','analysis','creative','render','waiting','success','error'];
const creation=s=>s==='creative'||s==='render';
const isWander=s=>!creation(s)&&s!=='reference';
const trans=p=>`translate3d(${((p[0]-.5)*100).toFixed(5)}cqw,${((p[1]-.5)*100).toFixed(5)}cqh,0) translate(-50%,-50%)`;
export function mountCosmicBackground(root){
 if(!root||!root.classList.contains('cosmic-bg'))throw Error('Missing isolated cosmic background');
 const refs=[...root.querySelectorAll('.ref-layer .ref-orb')];
 if(refs.length!==5)throw Error('CIS reference must have exactly five halos');
 const nativeOrbits=[...root.querySelectorAll('.v3-orbita')];
 if(nativeOrbits.length!==4)throw Error('CIS creation must have four native orbit nodes');
 const layer=document.createElement('div');layer.className='wander-layer';layer.setAttribute('aria-hidden','true');
 const items=refs.map((ref,i)=>{
  const orb=document.createElement('i');orb.className='wander-orb';orb.dataset.halo=T.names[i];orb.style.width=(T.size[i][1]*T.size[i][0]/T.size[i][1]*100*1672/941)+'cqh';
  orb.style.height=T.size[i][1]*100+'cqh';orb.style.transform=trans(T.base[i]);orb.style.cssText+=';'+T.nativeStyle;
  const surface=document.createElement('span');surface.className='wander-surface';surface.style.backgroundImage=ref.style.backgroundImage;
  // Restore circular lower lilac using same CIS-estimated crop extension; coral keeps original hue.
  if(T.names[i]==='lilas-inferior'){surface.style.backgroundImage='url(assets/lilas-inferior-motion.png)';orb.style.height=orb.style.width;}
  surface.style.setProperty('--spectrum-duration',(83+i*19)+'s');surface.style.setProperty('--spectrum-delay',(-i*13)+'s');orb.append(surface);layer.append(orb);return orb;
 });
 root.append(layer);
 let state='reference',desk='briefing',pathName='briefing',intensity=1,reduced=false,hidden=document.hidden,epoch=0,orbitEpoch=0,timer=null,creationRate=.035,transitioning=false;
 const media=matchMedia('(prefers-reduced-motion: reduce)');
 const orbitAnims=()=>nativeOrbits.map(e=>e.getAnimations().find(a=>a.animationName==='v3-giro')||e.getAnimations()[0]).filter(Boolean);
 const pathAnims=()=>items.flatMap(e=>e.getAnimations().filter(a=>String(a.animationName||'').startsWith('cw-')));
 const colorAnims=()=>items.flatMap(e=>e.querySelector('.wander-surface').getAnimations());
 const rootRect=()=>root.getBoundingClientRect();
 function centers(){const r=rootRect();return items.map(e=>{const q=e.getBoundingClientRect();return [(q.left+q.width/2-r.left)/r.width,(q.top+q.height/2-r.top)/r.height]});}
 function clear(){epoch++;if(timer!==null){clearTimeout(timer);timer=null;}transitioning=false;}
 const pauseAll=()=>{for(const a of [...orbitAnims(),...pathAnims(),...colorAnims()])a.pause();};
 function playRelevant(){if(hidden||reduced||media.matches||intensity===0)return;
  if(creation(state)){for(const a of orbitAnims())a.play();}else if(isWander(state)){for(const a of [...pathAnims(),...colorAnims()])a.play();}}
 function updateWanderRate(){
  let factor=state==='waiting'?.40:state==='success'?.65:state==='error'?.30:1;
  for(const a of pathAnims())a.updatePlaybackRate(Math.max(.05,intensity*factor));
  for(const a of colorAnims())a.updatePlaybackRate(Math.max(.05,intensity*.6));
 }
 function animateCreation(target,duration=2300,done=null){
  const from=creationRate,start=performance.now(),ticket=++orbitEpoch;
  const frame=t=>{if(ticket!==orbitEpoch)return;const q=Math.min(1,(t-start)/duration),e=q*q*(3-2*q);
   creationRate=from+(target-from)*e;for(const a of orbitAnims())a.updatePlaybackRate(creationRate);
   root.dataset.energy=creationRate>1?'fast':creationRate>.18?'mid':'calm';
   if(q<1)requestAnimationFrame(frame);else{transitioning=false;if(done)done();}};
  transitioning=true;requestAnimationFrame(frame);
 }
 function nearest(path,at){let k=0,best=Infinity;for(let j=0;j<path.points.length-1;j++){const p=path.points[j],d=(p[0]-at[0])**2+(p[1]-at[1])**2;if(d<best){best=d;k=j;}}return k;}
 function startPath(next,immediate=false){
  if(!(next in T.paths))next='briefing';clear();const ticket=epoch;pathName=next;root.dataset.trajectory=next;
  const target=T.paths[next],cur=centers(),phases=target.map((p,i)=>nearest(p,cur[i]));
  // Three interacting bodies must share exactly the same phase and duration.
  if(next==='analysis'){
   let b=Infinity,k=0;for(let j=0;j<target[2].points.length-1;j++){let d=0;for(let i=2;i<5;i++){const p=target[i].points[j];d+=(p[0]-cur[i][0])**2+(p[1]-cur[i][1])**2;}if(d<b){b=d;k=j;}}
   for(let i=2;i<5;i++)phases[i]=k;
  }
  const matrices=items.map(e=>getComputedStyle(e).transform);
  for(let i=0;i<5;i++){const e=items[i];e.style.transition='none';e.style.animation='none';e.style.transform=matrices[i]==='none'?trans(cur[i]):matrices[i];}
  // one layout flush per state transition, never per frame
  void root.offsetWidth;
  const duration=immediate?0:1600;transitioning=!immediate;
  for(let i=0;i<5;i++){const e=items[i];e.style.transition=duration?`transform ${duration}ms cubic-bezier(.45,.05,.3,1)`:'none';e.style.transform=trans(target[i].points[phases[i]]);}
  function begin(){
   if(ticket!==epoch)return;timer=null;transitioning=false;
   for(let i=0;i<5;i++){
    const e=items[i],p=target[i],phase=phases[i]/(p.points.length-1);
    e.style.transition='none';e.style.animation=`${p.name} ${p.duration}s linear ${(-phase*p.duration).toFixed(6)}s infinite`;
   }
   void root.offsetWidth;updateWanderRate();if(hidden||reduced||media.matches||intensity===0)pauseAll();else playRelevant();
  }
  if(duration)timer=setTimeout(begin,duration+25);else begin();
 }
 function apply(leavingCreation=false){
  if(reduced||media.matches||intensity===0){
   clear();orbitEpoch++;root.dataset.reduced='true';root.dataset.motionKind='static';root.dataset.state='reference';pauseAll();return;
  }
  root.dataset.reduced='false';root.dataset.state=state;
  if(state==='reference'){clear();root.dataset.motionKind='static';for(const a of [...pathAnims(),...colorAnims()])a.pause();if(leavingCreation&&!hidden)animateCreation(.035,1500,()=>orbitAnims().forEach(a=>a.pause()));else orbitAnims().forEach(a=>a.pause());return;}
  if(creation(state)){
   clear();root.dataset.motionKind='creation';for(const a of [...pathAnims(),...colorAnims()])a.pause();
   if(!hidden)for(const a of orbitAnims())a.play();
   animateCreation(Math.min(3,3*intensity),2300);return;
  }
  root.dataset.motionKind='wander';root.dataset.energy='calm';if(leavingCreation&&!hidden)animateCreation(.035,1500,()=>orbitAnims().forEach(a=>a.pause()));else orbitAnims().forEach(a=>a.pause());
  const next=state==='analysis'?'analysis':desk;
  startPath(next);playRelevant();
 }
 function setState(next){if(!states.includes(next))throw Error('Unknown state');const old=state;state=next;
  if(old===next&&root.dataset.reduced==='false'){if(creation(next)){if(!hidden)playRelevant();}else if(isWander(next))updateWanderRate();return;}
  // On leaving exceptional creation the circular layer fades while wander
  // enters its nearest path. The native rotation slows smoothly before pause.
  if(isWander(old)&&isWander(next)&&old!=='analysis'&&next!=='analysis'&&!reduced&&!media.matches&&intensity>0){root.dataset.state=next;updateWanderRate();return;}
  apply(creation(old)&&!creation(next));
 }
 function setDesk(next){if(next==='biblioteca')next='briefing';if(!(next in DESK_SPEEDS))throw Error('Unknown desk');if(next===desk)return;desk=next;root.dataset.desk=desk;
  if(isWander(state)&&state!=='analysis'&&!reduced&&!media.matches&&intensity>0)startPath(next);}
 function setReduced(on){const was=reduced;reduced=!!on;if(was!==reduced||media.matches)apply();}
 function setIntensity(value){const prev=intensity;intensity=Math.max(0,Math.min(2.5,Number(value)||0));if(!intensity||!prev){apply();return;}
  if(creation(state)&&!reduced&&!media.matches)animateCreation(Math.min(3,3*intensity),1200);else if(isWander(state))updateWanderRate();}
 function visibility(){hidden=document.hidden;if(hidden)pauseAll();else playRelevant();}
 const onMedia=()=>apply();
 document.addEventListener('visibilitychange',visibility);media.addEventListener('change',onMedia);
 root.dataset.motionKind='static';root.dataset.trajectory='reference';root.dataset.desk=desk;
 requestAnimationFrame(()=>{for(const a of orbitAnims()){a.updatePlaybackRate(creationRate);a.pause();}pauseAll();});
 return {setState,setDesk,setReduced,setIntensity,getState:()=>({state,desk,trajectory:state==='reference'?'reference':creation(state)?'creation':pathName,rate:creation(state)?creationRate:intensity,reduced:hidden||reduced||media.matches,hidden,transitioning,liveNodes:creation(state)?4:isWander(state)?5:0}),dispose:()=>{clear();orbitEpoch++;pauseAll();document.removeEventListener('visibilitychange',visibility);media.removeEventListener('change',onMedia);layer.remove();}};
}
