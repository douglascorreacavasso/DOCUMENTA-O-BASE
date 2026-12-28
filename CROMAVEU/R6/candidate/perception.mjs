const engines=['LOCAL-RGBA','OTA','OCROTA','VOTRA','IRIS','CIS','JANUS','GARIMPO'];
const color=s=>typeof s==='string'&&/^#[0-9a-f]{6}$/i.test(s);
export function validatePerception(r){
 if(!r||r.schema!=='cromaveu.perception/v1'||!engines.includes(r.engine)||typeof r.version!=='string'||!r.version||r.version.length>100||typeof r.sourceSha256!=='string'||!(/^[a-f0-9]{64}$/).test(r.sourceSha256)||!Number.isInteger(r.width)||!Number.isInteger(r.height)||r.width<1||r.height<1||r.width*r.height>30000000||!Array.isArray(r.palette)||r.palette.length>20||!r.palette.every(x=>color(x.color)&&Number.isFinite(x.weight)&&x.weight>=0&&x.weight<=1)||!Array.isArray(r.regions)||r.regions.length>256||!r.regions.every(x=>color(x.color)&&[x.x,x.y,x.w,x.h].every(Number.isFinite)&&x.x>=0&&x.y>=0&&x.w>0&&x.h>0&&x.x+x.w<=1.00001&&x.y+x.h<=1.00001))throw Error('Contrato de percepção inválido');
 return {schema:r.schema,engine:r.engine,version:r.version,sourceSha256:r.sourceSha256,width:r.width,height:r.height,palette:r.palette.map(x=>({color:x.color,weight:x.weight})),regions:r.regions.map(x=>({x:x.x,y:x.y,w:x.w,h:x.h,color:x.color}))}
}
const hex=v=>Math.min(255,Math.floor(v/24)*24+12).toString(16).padStart(2,'0');
function dominant(data,width,height,x0=0,y0=0,x1=width,y1=height){let m=new Map(),total=0;for(let y=y0;y<y1;y++)for(let x=x0;x<x1;x++){let i=(y*width+x)*4;if(data[i+3]<128)continue;let k='#'+hex(data[i])+hex(data[i+1])+hex(data[i+2]);m.set(k,(m.get(k)||0)+1);total++}return [...m].sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0])).map(([color,n])=>({color,weight:n/Math.max(1,total)}))}
export function mineRGBA(data,width,height,sourceSha256,sourceWidth=width,sourceHeight=height){
 if(!ArrayBuffer.isView(data)||!Number.isInteger(width)||!Number.isInteger(height)||width<1||height<1||width*height>65536||data.length!==width*height*4)throw Error('Amostra RGBA inválida');
 let palette=dominant(data,width,height).slice(0,8),regions=[],cols=Math.min(4,width),rows=Math.min(4,height);
 for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){let x0=Math.floor(i*width/cols),x1=Math.floor((i+1)*width/cols),y0=Math.floor(j*height/rows),y1=Math.floor((j+1)*height/rows),c=dominant(data,width,height,x0,y0,x1,y1)[0];if(c)regions.push({x:x0/width,y:y0/height,w:(x1-x0)/width,h:(y1-y0)/height,color:c.color})}
 return validatePerception({schema:'cromaveu.perception/v1',engine:'LOCAL-RGBA',version:'1.0',sourceSha256,width:sourceWidth,height:sourceHeight,palette,regions})
}
export async function mineImage(file){
 if(!file||!['image/png','image/jpeg','image/webp'].includes(file.type)||file.size>12_000_000)throw Error('Escolha PNG/JPEG/WebP de até 12 MB');
 let bytes=await file.arrayBuffer(),sha=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))).map(v=>v.toString(16).padStart(2,'0')).join('');let im=await createImageBitmap(file);try{if(im.width*im.height>30_000_000)throw Error('Imagem excede 30 megapixels');let k=Math.min(1,256/Math.max(im.width,im.height)),cw=Math.max(1,Math.round(im.width*k)),ch=Math.max(1,Math.round(im.height*k));let cv=document.createElement('canvas');cv.width=cw;cv.height=ch;let ctx=cv.getContext('2d',{willReadFrequently:true});ctx.drawImage(im,0,0,cw,ch);return mineRGBA(ctx.getImageData(0,0,cw,ch).data,cw,ch,sha,im.width,im.height)}finally{im.close()}
}
