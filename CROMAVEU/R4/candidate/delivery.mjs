import * as c from './core.mjs';
import * as R from './responsive.mjs';
import {itemsFor,getDevice} from './responsive-contract.mjs';
import {resolveDataShape} from './data-contract.mjs';
import {approvedArt} from './asset-bits.mjs';
export const DELIVERY_SCHEMA='cromaveu.delivery/v1';
const enc=new TextEncoder(), fail=m=>{throw Error('Entrega: '+m)},esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;');
async function sha(s){return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',enc.encode(s)))).map(v=>v.toString(16).padStart(2,'0')).join('')}
const allowedTags=new Set(['svg','rect','ellipse','text','g','image','defs','linearGradient','radialGradient','stop','filter','feDropShadow','path','circle','clipPath']);
const allowedAttrs=new Set(['xmlns','width','height','viewBox','fill','stroke','stroke-width','x','y','rx','ry','cx','cy','r','font-family','font-size','font-weight','visibility','transform','id','href','preserveAspectRatio','x1','y1','x2','y2','stop-color','offset','dx','dy','stdDeviation','flood-color','flood-opacity','filter','clip-path','d','opacity','stroke-linecap','stroke-linejoin','stroke-dasharray']);
const pngs=new Set(Object.values(approvedArt).map(x=>'data:image/png;base64,'+x));
export function validateSvgMarkup(markup){
 if(typeof markup!=='string'||markup.length>4_000_000||!markup.startsWith('<svg ')||!markup.endsWith('</svg>'))fail('SVG fora do limite');
 let seen=0,stack=[];for(const tag of markup.matchAll(/<([^<>]+)>/g)){
  seen++;let body=tag[1],closing=body.startsWith('/'),self=body.endsWith('/'),m=/^([A-Za-z][A-Za-z0-9]*)(.*)$/.exec(closing?body.slice(1):self?body.slice(0,-1):body);if(!m||!allowedTags.has(m[1]))fail('elemento SVG desconhecido');
  if(closing){if(m[2]||stack.pop()!==m[1])fail('estrutura SVG inválida');continue}
  let tail=m[2],attrs=new Set(),match;while(tail.trim()){match=/^\s+([A-Za-z][A-Za-z0-9-]*)="([^"]*)"/.exec(tail);if(!match||!allowedAttrs.has(match[1])||attrs.has(match[1]))fail('atributo SVG não permitido');attrs.add(match[1]);let [_,k,v]=match;if(k==='href'){if(m[1]!=='image'||!pngs.has(v))fail('ativo não autorizado')}else if(k==='xmlns'){if(v!=='http://www.w3.org/2000/svg')fail('namespace inválido')}else if((/url\(/i.test(v)&&!/^url\(#[A-Za-z0-9_-]+\)$/.test(v))||/javascript:|data:|https?:|[<>]/i.test(v))fail('atributo remoto ou executável');tail=tail.slice(match[0].length)}
  if(!self)stack.push(m[1]);
 }
 if(stack.length||seen<2||/<(?!\/?[A-Za-z])[^\n]*/.test(markup))fail('estrutura inválida');return true
}
function scoped(svg,scope){return svg.replace(/\bid="([A-Za-z0-9_-]+)"/g,(_,x)=>'id="'+scope+'-'+x+'"').replace(/url\(#([A-Za-z0-9_-]+)\)/g,(_,x)=>'url(#'+scope+'-'+x+')')}
function deviceShapes(p,d){return d==='desktop'?p.screen.items.map(a=>resolveDataShape(p,a)):itemsFor(p,d).map(a=>resolveDataShape(p,a.shape,{sourceId:a.sourceId,linked:a.linked,overrides:a.overrides}))}
export async function buildOffline(p,{allowEmbeddedArt=false,tabletAt=900,mobileAt=520}={}){
 c.validate(p);if(!Number.isInteger(tabletAt)||!Number.isInteger(mobileAt)||mobileAt<320||tabletAt>1800||tabletAt-mobileAt<120)fail('breakpoints inválidos');
 let before=JSON.stringify(p),devices=['desktop','tablet','mobile'],variants=[],art=new Set();for(let d of devices){let shapes=deviceShapes(p,d);for(let a of shapes){if(!['rect','ellipse','text'].includes(a.type))fail('camada não suportada');if(a.asset&&Object.hasOwn(approvedArt,a.asset)&&!a.hiddenDesktop)art.add(a.asset)}
  let svg=d==='desktop'?c.svg(p):R.deviceSVG(p,d);validateSvgMarkup(svg);let dims=d==='desktop'?p.screen:getDevice(p,d);variants.push({device:d,width:dims.width,height:dims.height,layers:shapes.filter(a=>!a.hiddenDesktop).length,svg,sha256:await sha(svg)});
 }
 if(art.size&&!allowEmbeddedArt)fail('confirme autorização para incluir as artes embutidas do projeto');
 let title=esc(p.screen.name),css='*{box-sizing:border-box}html,body{margin:0;background:'+p.tokens.surface+';min-height:100%;}main{display:grid;justify-items:center;padding:0}figure{display:none;width:100%;margin:0}figure[data-device="desktop"]{display:block}svg{display:block;width:100%;height:auto;max-width:100%;}figure>svg{margin-inline:auto;}@media(max-width:'+tabletAt+'px){figure[data-device="desktop"]{display:none}figure[data-device="tablet"]{display:block}}@media(max-width:'+mobileAt+'px){figure[data-device="tablet"]{display:none}figure[data-device="mobile"]{display:block}}';
 let body=variants.map(a=>'<figure data-device="'+a.device+'" style="max-width:'+a.width+'px" aria-label="'+a.device+'">'+scoped(a.svg,a.device).replace('<svg ','<svg role="img" aria-label="'+title+'" ' )+'</figure>').join('');
 let html='<!doctype html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; style-src \'unsafe-inline\'; script-src \'none\'; connect-src \'none\'; object-src \'none\'; form-action \'none\'; base-uri \'none\'"><title>'+title+'</title><style>'+css+'</style></head><body><main>'+body+'</main></body></html>';
 if(enc.encode(html).length>12_000_000)fail('HTML supera 12 MB');
 let gates=c.gates(p),manifest={schema:DELIVERY_SCHEMA,projectId:p.id,sourceScreenId:p.screen.id,sourceProjectSHA256:await sha(before),htmlSHA256:await sha(html),cssSHA256:await sha(css),breakpoints:{tabletAt,mobileAt},artboards:variants.map(({svg,...meta})=>meta),embeddedAssets:[...art].sort(),snapshot:true,externalNetwork:false,scripts:false,gates:gates.map(x=>({label:x.label,pass:x.pass})),limitations:['SVG vetorial dentro de HTML/CSS responsivo','Dados e componentes resolvidos na exportação; sem conexão futura','Sem navegação, formulários reais ou backend','Acessibilidade semântica integral não homologada']};
 if(JSON.stringify(p)!==before)fail('projeto mudou durante exportação');return {html,manifest,variants}
}
