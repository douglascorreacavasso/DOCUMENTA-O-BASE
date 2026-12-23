'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=__dirname,V=require('./vision.js'),A=require('./advanced.js');
const width=720,height=450;const a={width,height,rgba:new Uint8Array(fs.readFileSync(path.join(root,'a.rgba')))},b={...a,rgba:a.rgba.slice()};
const change={x:300,y:100,w:40,h:20};
for(let y=change.y;y<change.y+change.h;y++)for(let x=change.x;x<change.x+change.w;x++){const i=(y*width+x)*4;for(let k=0;k<3;k++)b.rgba[i+k]=a.rgba[i+k]<128?255:0}
const self=V.diff(a,a,30),d=V.diff(a,b,30);
assert.equal(self.changedPixels,0);assert.equal(d.changedPixels,800);assert.deepEqual(d.box,change);
const r={x:d.box.x/width*100,y:d.box.y/height*100,w:d.box.w/width*100,h:d.box.h/height*100};
const merged=A.mergeRegions([], [r]),again=A.mergeRegions(merged.cells,[r]);
assert.equal(merged.added,1);assert.equal(again.added,0);assert.throws(()=>V.diff(a,{...a,width:719},30));
assert.throws(()=>A.mergeRegions([],[{x:99,y:99,w:20,h:20}]));
console.log(JSON.stringify({source:'real PRISMA Edge screenshot, downsampled to 720x450, synthetic planted patch; no semantic inference',engine:'RIP diff and mergeRegions pinned 8b74e8c3',self_changed:self.changedPixels,planted_changed:d.changedPixels,box:d.box,mean_absolute_error:d.meanAbsoluteError,added:merged.added,duplicate_added:again.added,invalid_dimension_rejected:true,invalid_region_rejected:true,cells:merged.cells},null,2));
