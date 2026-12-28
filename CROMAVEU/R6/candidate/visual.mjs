import {resolveDataShape} from './data-contract.mjs';
import {studyProject,studyProjection} from './study-layout.mjs';
import * as c from './core.mjs';
export function ratio(a,b){
 const l=x=>{if(!/^#[0-9a-fA-F]{6}$/.test(x))throw Error('Cor inválida');const rgb=[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return .2126*rgb[0]+.7152*rgb[1]+.0722*rgb[2]};
 const x=l(a),y=l(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);
}
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
export function responsiveSVG(p,width){
 c.validate(p);if(![420,225,390,205].includes(width))throw Error('Artboard inválido'); const factor=width/720; const height=p.screen.height;
 const responsive=studyProjection(p,width,height);
 if(responsive)return '<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+height+'" viewBox="0 0 '+width+' '+height+'"><rect width="'+width+'" height="'+height+'" fill="'+p.tokens.surface+'"/>'+responsive.map(a=>c.renderShape(resolveDataShape(p,a),p.tokens,'p'+width)).join('')+'</svg>';
 return '<svg xmlns="http://www.w3.org/2000/svg" width="'+width+'" height="'+height+'" viewBox="0 0 '+width+' '+height+'"><rect width="'+width+'" height="'+height+'" fill="'+p.tokens.surface+'"/>'+p.screen.items.map(a=>c.renderShape(resolveDataShape(p,{...a,x:a.x*factor,w:a.w*factor,fontSize:a.fontSize??Math.max(10,18*Math.sqrt(factor))}),p.tokens,'p'+width)).join('')+'</svg>';
}
export function arrange(p,{direction='horizontal',alignment='center',gap=16,padding=24}={}){
 if(!['horizontal','vertical'].includes(direction)||!['start','center','end'].includes(alignment)||!Number.isFinite(gap)||gap<0||gap>100||!Number.isFinite(padding)||padding<0||padding>100)throw Error('Configuração de layout inválida');
 return c.change(p,n=>{let x=padding,y=padding;for(let a of n.screen.items){if(direction==='horizontal'){if(x+a.w>720-padding)throw Error('Componentes não cabem na linha; reduza a largura.');a.x=x;a.y=alignment==='start'?y:alignment==='center'?(n.screen.height-a.h)/2:n.screen.height-a.h-padding;x+=a.w+gap}else{if(y+a.h>n.screen.height-padding)throw Error('Componentes não cabem na coluna; reduza a altura.');a.y=y;a.x=alignment==='start'?padding:alignment==='center'?(720-a.w)/2:720-a.w-padding;y+=a.h+gap}if(a.x<0||a.y<0||a.x+a.w>720||a.y+a.h>n.screen.height)throw Error('Componentes não cabem; preserve a tela e reduza espaçamento.')}});
}
export function study(){return studyProject()}
