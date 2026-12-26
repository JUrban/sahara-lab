'use strict';
const assert=require('node:assert/strict');
const S=require('../docs/assets/sequence.js');
const {base,simulate,examples,maxArea}=S;
const close=(a,b)=>assert(Math.abs(a-b)<Math.max(1,Math.abs(a),Math.abs(b))*1e-8, a+' and '+b+' differ');
const orders=S.orders();
assert.equal(orders.length,70);
assert.equal(new Set(orders).size,70);
const expected={alternating:[8,0,1000,2000,0],clustered:[5,13500,14500,2000,0],dryStart:[4,18000,14500,1500,5000],split:[6,9000,10000,2000,0]};
for (const [k,v] of Object.entries(expected)){
 const {met,gap,spill,lost,end,demand,supply}=simulate(examples[k]);
 assert.deepEqual([met,gap,spill,lost,end],v);
 assert.equal(demand,48000);assert.equal(supply,51000);
}
close(maxArea(examples.alternating),4);
close(maxArea(examples.dryStart),1);
close(maxArea(examples.clustered),1+5000/(1500*(1/.9+1/.9**2+1/.9**3+1/.9**4)));
const outcomes=S.all();
assert.deepEqual(outcomes.paths.reduce((p,k)=>(p[k.met]=(p[k.met]||0)+1,p),{}),{4:1,5:16,6:36,7:16,8:1});
assert.equal(S.all({...base,loss:0,capacity:18000}).full,14);
assert.equal(S.all({...base,loss:10,capacity:50000}).full,1);
assert.equal(S.all({...base,capacity:0}).full,0);
assert.throws(()=>simulate('WWWWDDDD',{...base,initial:5001}),/Starting/);
assert.throws(()=>simulate('xxxx'),/eight/);
assert.throws(()=>simulate('WWWWDDDD',{...base,loss:-1}),/loss/);
assert.throws(()=>simulate('WWWWDDDD',{...base,wet:49}),/wet/);
let count=0;
for(const capacity of [0,5000,12642.54,18000,24000,30000]){
 for(const loss of [0,5,10,20,100]){
  for(const initial of [0,capacity]){
   for(const order of orders){
    const p={...base,loss,initial,capacity};
    const s=simulate(order,p);
    close(initial+s.supply,s.demand-s.gap+s.end+s.spill+s.lost);
    for(const row of s.rows) {
     close(row.start+row.incoming,row.used+row.end+row.excess+row.loss);
     assert(row.end<=capacity && row.end>=0 && row.excess>=0 && row.used>=0);
     assert(row.used<=row.demand && row.loss>=0 && row.loss<=row.start);
    }
    count++;
   }
  }
 }
}
console.log('Annual and full-period mass balance passed for '+count+' paths including zero storage and total storage loss.');

