export const DESK_SPEEDS={briefing:.035,cartografia:.060,wireframe:.045,atelie:.095,sistema:.055,layout:.075,dados:.085,variacoes:.105,prototipo:.135,pesquisa:.065,homologacao:.040,entrega:.052};
export function mountCosmicBackground(root){
  if(!root || !root.classList.contains("cosmic-bg")) throw Error("Missing isolated cosmic background");
  let state="reference", desk="briefing", current=.035, epoch=0, reduced=false, hidden=false;
  const motion=[...root.querySelectorAll(".v3-orbita")];
  const anims=()=>motion.map(e=>e.getAnimations().find(a=>a.animationName==="v3-giro")||e.getAnimations()[0]).filter(Boolean);
  const media=matchMedia("(prefers-reduced-motion: reduce)");
  const pause=()=>anims().forEach(a=>a.pause());
  const resume=()=>anims().forEach(a=>a.play());
  function rate(target,duration=1800){
    const v0=current,start=performance.now(),ticket=++epoch;
    function frame(t){
      if(ticket!==epoch)return;
      const q=Math.min(1,(t-start)/duration),e=q*q*(3-2*q);
      current=v0+(target-v0)*e;
      for(const a of anims()) a.updatePlaybackRate(current);
      root.dataset.energy=current>1?"fast":current>.18?"mid":"calm";
      if(q<1)requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }
  function setState(next){
    if(!["reference","idle","analysis","creative","render","waiting","success","error"].includes(next)) throw Error("Unknown state");
    state=next;
    if(reduced||media.matches){root.dataset.reduced="true";pause();return;}
    if(next==="reference"){root.dataset.state="reference";epoch++;pause();return;}
    root.dataset.state=next;root.dataset.reduced="false";if(!hidden)resume();
    const target=next==="creative"||next==="render"?3:next==="analysis"?.35:next==="waiting"?.025:next==="success"?.08:next==="error"?.035:DESK_SPEEDS[desk];
    rate(target,next==="creative"||next==="render"?2300:1600);
  }
  function setDesk(next){if(!(next in DESK_SPEEDS))throw Error("Unknown desk");desk=next;if(state==="idle")rate(DESK_SPEEDS[desk],900);}
  function setReduced(on){reduced=!!on;root.dataset.reduced=String(reduced||media.matches);if(reduced||media.matches){epoch++;pause();}else if(state!=="reference")setState(state);}
  function visibility(){hidden=document.hidden;if(hidden)pause();else if(state!=="reference"&&!reduced&&!media.matches)resume();}
  document.addEventListener("visibilitychange",visibility);media.addEventListener("change",()=>setReduced(reduced));
  requestAnimationFrame(()=>{for(const a of anims()){a.updatePlaybackRate(current);a.pause();}});
  return {setState,setDesk,setReduced,getState:()=>({state,desk,rate:current,reduced,hidden}),dispose:()=>{epoch++;pause();document.removeEventListener("visibilitychange",visibility);}};
}
