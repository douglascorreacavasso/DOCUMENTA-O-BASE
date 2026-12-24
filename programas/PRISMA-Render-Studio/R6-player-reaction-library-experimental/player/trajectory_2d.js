'use strict';
const A=require('./animation_assembly.js');
const exact=(x,keys)=>x&&typeof x==='object'&&!Array.isArray(x)&&Object.keys(x).sort().join(',')===keys.split(',').sort().join(',');
function box(f){let x0=f.width,y0=f.height,x1=0,y1=0;for(let y=0;y<f.height;y++)for(let x=0;x<f.width;x++)if(f.rgba[(y*f.width+x)*4+3]){x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x+1);y1=Math.max(y1,y+1);}if(x0>=x1||y0>=y1)throw Error('empty pose');return [x0,y0,x1,y1];}
function compose(source,track,width,height,count){
 if(!Number.isInteger(width)||!Number.isInteger(height)||width<1||height<1||width>256||height>256||!Number.isInteger(count)||count<2||count>16||!Array.isArray(track)||track.length<2||track.length>16)throw Error('invalid envelope');
 const f=A.align([source])[0];const [x0,y0,x1,y1]=box(f),w=x1-x0,h=y1-y0;
 let last=-1;for(const k of track){if(!exact(k,'t,x,y')||![k.t,k.x,k.y].every(Number.isFinite)||k.t<=last||k.t<0||k.t>1||k.x<0||k.x>1||k.y<0||k.y>1)throw Error('invalid keyframe');last=k.t;}
 if(track[0].t!==0||track.at(-1).t!==1)throw Error('missing endpoints');
 // Every keyframe itself must fit, not just sampled frames. Linear convex path then fits between.
 const xy=(k)=>[Math.round(k.x*width-w/2),Math.round(k.y*height-h/2)];
 for(const k of track){const [x,y]=xy(k);if(x<0||y<0||x+w>width||y+h>height)throw Error('outside canvas');}
 const out=[],positions=[];for(let i=0;i<count;i++){const t=i/(count-1);const a=track.filter(k=>k.t<=t).at(-1),b=track.find(k=>k.t>t)||a,u=a===b?0:(t-a.t)/(b.t-a.t);const [x,y]=xy({x:a.x+(b.x-a.x)*u,y:a.y+(b.y-a.y)*u});
 const rgba=new Uint8ClampedArray(width*height*4);for(let j=0;j<h;j++)rgba.set(f.rgba.subarray(((y0+j)*f.width+x0)*4,((y0+j)*f.width+x1)*4),((y+j)*width+x)*4);
 const q={width,height,rgba};out.push(q);positions.push(box(q));
 }return {frames:A.align(out),positions,sourceBox:[x0,y0,x1,y1]};
}
module.exports={compose,box};