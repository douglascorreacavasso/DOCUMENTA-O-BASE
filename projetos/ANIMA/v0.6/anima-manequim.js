/* ANIMA opt-in importer for the real MOTRIZ Manequim CPU 0.1.1 result.
 * One independent local Z joint per clip; no inferred 3D pose or simultaneous joint motion.
 */
(function(root,factory){const api=factory(typeof module==='object'?null:root.AnimaRig);if(typeof module==='object')module.exports=api;else root.AnimaManequim=api;})(globalThis,(defaultRig)=>{
'use strict';
const abstain=reason=>({estado:'abster',reason,homologado:false});
function convert(result,bones,boneId,R=defaultRig){
 if(!R||typeof R.validateClip!=='function')return abstain('Rig indisponível');
 if(!Array.isArray(bones)||!bones.some(b=>b.id===boneId)||!bones.some(b=>b.parent===boneId))return abstain('Escolha articulação existente com um descendente');
 if(!result||result.estado!=='candidate_clip')return abstain('Manequim não entregou clipe candidato');
 if(result.scope!=='single_axis_virtual_markers_not_human_pose')return abstain('Contrato de marcador virtual não reconhecido');
 const clip=result.clip,ex=result.expected_normalized;
 if(!clip||clip.schema!=='anima.clip/1'||!Array.isArray(clip.keys)||clip.keys.length<2||clip.keys.length>120||!Array.isArray(ex)||ex.length!==clip.keys.length||!Number.isFinite(clip.duration)||clip.duration<.1||clip.duration>60)return abstain('Duração ou amostras inválidas');
 let prev=-1,az=null;
 const keys=[];
 for(let i=0;i<clip.keys.length;i++){
  const k=clip.keys[i],v=ex[i];
  if(!k||k.bone!=='base'||!Number.isFinite(k.t)||k.t<=prev||k.t<0||k.t>clip.duration||!Array.isArray(k.rotation)||k.rotation.length!==3||!k.rotation.every(Number.isFinite)||k.rotation[0]!==0||k.rotation[1]!==0||Math.abs(k.rotation[2])>180)return abstain('Apenas rotação local Z em uma articulação');
  if(az!==null&&Math.abs(k.rotation[2]-az)>180)return abstain('Descontinuidade angular ±180°, não interpolar automaticamente');
  if(!Array.isArray(v)||v.length!==3||!v.every(Number.isFinite)||Math.abs(v[2])>1e-8)return abstain('Evidência de vínculo inválida');
  const theta=k.rotation[2]*Math.PI/180,err=Math.hypot(v[0]-Math.cos(theta),v[1]-Math.sin(theta),v[2]);
  if(err>.026)return abstain('Evidência do comprimento/eixo inconsistente');
  keys.push({bone:boneId,t:k.t,rotation:[0,0,k.rotation[2]]});prev=k.t;az=k.rotation[2];
 }
 if(keys[0].t!==0||Math.abs(keys.at(-1).t-clip.duration)>1e-8)return abstain('Extremos temporais ausentes');
 try{
  const mapped=R.validateClip({schema:'anima.clip/1',name:'Manequim Z | '+boneId,duration:clip.duration,keys},bones);
  return {estado:'candidate_clip',clip:mapped,bone:boneId,axis:'local-Z',homologado:false,scope:'ligação virtual planar isolada; não reconstrução multieixo'};
 }catch{return abstain('Validação nativa do rig rejeitou clipe');}
}
return {convert};
});

