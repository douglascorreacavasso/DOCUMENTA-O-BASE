export function catalog(seed){
 if(seed?.schema!=='cromaveu-library-seed/v1'||seed.effects?.schema!=='cromaveu-effects/v1'||!Array.isArray(seed.portfolio?.entries)||!Array.isArray(seed.effects.entries)||!Array.isArray(seed.effects.component_types))throw Error('Catálogo incompatível');
 const portfolio=seed.portfolio.entries.map(e=>{if(typeof e.project!=='string'||typeof e.kind!=='string'||typeof e.git_blob_sha!=='string'||!e.approval_status?.includes('pixel-review-required'))throw Error('Referência sem revisão');return {project:e.project,kind:e.kind,provenance:e.git_blob_sha,status:'quarantine'}});
 const effects=seed.effects.entries.map(e=>{if(typeof e.id!=='string'||typeof e.name!=='string'||typeof e.license_status!=='string'||typeof e.implementation!=='string'||typeof e.source!=='string')throw Error('Descritor incompleto');return {id:e.id,name:e.name,license:e.license_status,source:e.source,status:e.category==='visual-reference'?'quarantine':'descriptor-only',executable:false}});
 return {portfolio,effects,componentCount:seed.effects.component_types.length};
}

export function curated(manifest){
 if(manifest?.schema!=='cromaveu-curated-designs/v1'||!Array.isArray(manifest.entries))throw Error('Manifesto incompatível');
 const seen=new Set();
 return manifest.entries.flatMap(e=>{
 if(!/^ref-D\d\d-I\d\d\.png$/.test(e.local_file)||!/^([0-9a-f]{64})$/.test(e.content_sha256)||e.approval_status!=='pixel-reviewed/private-layout-reference'||e.captured_actual!==false||typeof e.source_license!=='string'||typeof e.project!=='string')throw Error('Referência curada inválida');
 if(seen.has(e.content_sha256))return [];
 seen.add(e.content_sha256);return [{file:e.local_file,hash:e.content_sha256,project:e.project,license:e.source_license,kind:e.kind}];
 });
}
