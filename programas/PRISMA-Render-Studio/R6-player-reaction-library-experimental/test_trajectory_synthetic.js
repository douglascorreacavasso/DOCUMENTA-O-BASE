'use strict';
const assert=require('node:assert/strict'),T=require('./player/trajectory_2d.js');
const src={width:16,height:16,rgba:new Uint8ClampedArray(16*16*4)};
for(let y=4;y<12;y++)for(let x=4;x<12;x++)src.rgba.set([20,80,140,255],(y*16+x)*4);
const up=T.compose(src,[{t:0,x:.5,y:.75},{t:1,x:.5,y:.25}],32,32,8);
assert.equal(up.frames.length,8);assert.ok(up.positions.every((p,i)=>p[0]===up.positions[0][0]&&(!i||p[1]<up.positions[i-1][1])));
const orbit=T.compose(src,Array.from({length:9},(_,i)=>({t:i/8,x:.5+.2*Math.cos(i*Math.PI/4),y:.5+.2*Math.sin(i*Math.PI/4)})),32,32,9);
assert.deepEqual(orbit.positions[0],orbit.positions.at(-1));assert.ok(new Set(orbit.positions.map(x=>x.join(','))).size===8);
assert.throws(()=>T.compose(src,[{t:0,x:0,y:.5},{t:1,x:.5,y:.5}],32,32,8),/outside canvas/);
assert.throws(()=>T.compose(src,[{t:0,x:.5,y:.5},{t:.5,x:.5,y:.5}],32,32,8),/missing endpoints/);
for(const f of [...up.frames,...orbit.frames]){let n=0;for(let i=0;i<f.rgba.length;i+=4)if(f.rgba[i+3]){assert.deepEqual(Array.from(f.rgba.slice(i,i+4)),[20,80,140,255]);n++;}assert.equal(n,64);}
console.log('17 frames with identical visible synthetic pixels; monotonic vertical, closed orbit, off-canvas and invalid endpoint rejected');