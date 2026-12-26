'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const replay=require('../docs/assets/replay.js');
const root=path.join(__dirname,'../docs');
const doc=fs.readFileSync(path.join(root,'replay.html'),'utf8');
const {series,alternatives}=JSON.parse(doc.match(/id="replayData" type="application\/json">(.+?)<\/script>/)[1]);
function read(name) {
 const cmd='import csv,json,sys;print(json.dumps(list(csv.DictReader(open(sys.argv[1],encoding="utf8",newline="")))))';
 return JSON.parse(require('node:child_process').execFileSync(process.env.PYTHON||'python',['-c',cmd,path.join(root,'data','replay-'+name+'.csv')]));
}
const close=(x,y)=>assert(Math.abs(x-y)<1e-6,x+' != '+y);
const tests=read('tests');
assert.equal(tests.length,396);
const visited=new Set();
for(const row of tests){
 const p={...replay.settings,order:row.order,area:+row.area_m2,profile:row.profile,capacity:+row.design.replace("L","")||5000};
 const result=replay.solve(series[row.station],p);
 const selected=result[row.design]||result.custom;
 for (const [key,idx] of [['litres','capacity_l'],['opening','opening_2018_l'],['met','met_months'],['gap','unmet_l'],['spill','spilled_l'],['closing','end_l']]) close(selected[key],+row[idx]);
 visited.add([row.station,p.order,p.area,p.profile].join('-'));
}
assert.equal(visited.size,108);
for (const r of read('gaps')){
 const i=12*(+r.start_year-2008)+6;
 const n=r.window==='Jul–Sep'?3:12;
 assert.deepEqual(replay.gap(series[r.station].slice(i,i+n)),[+r.shortest_possible_max_gap_days,+r.longest_possible_max_gap_days]);
}
let count=0;
for (const r of read('sensitivity')){
 const alt=alternatives.find(a=>a.key===r.key&&a.year===+r.year);
 const rows=series[r.station].map(row=>row.slice());
 alt.mm.forEach((v,k)=>{rows[12*(alt.year-2008)+alt.start-1+k][2]=Math.round(10*v)});
 const p={...replay.settings,profile:r.profile,order:r.order};
 const result=replay.solve(rows,p)[r.design];
 close(result.gap,+r.alternative_unmet_l);
 close(result.met,+r.alternative_met);
 close(result.litres,+r.capacity_l);
 count++;
}
assert.equal(count,72);
const input=series["N'Guigmi"];
const z=replay.solve(input);
assert.equal(z.decade.gap,1052.5);
assert.equal(z.decade.rows[150][4],962.5);
const noRain=replay.solve(input,{...replay.settings,percent:0});
assert.equal(noRain.mean,null);
assert.equal(noRain.decade,null);
assert.equal(noRain.custom.gap,84000);
for(const key of ['area','percent','capacity','annual']){
 for(const k of [-1,0.5,1e10,NaN])assert.throws(()=>replay.solve(input,{...replay.settings,[key]:k}));
}
for (const profile of ['summer','winter','flat']){
 for (const order of ['net','rain_first','demand_first']){
   for(const target of [1,1023,1000000]){
     const p={...replay.settings,profile,order,annual:target,area:5000,capacity:10000000,percent:100};
     const result=replay.solve(input,p);
     for(const [start,q,d,u,gap,spill,end] of result.custom.rows) {
       close(q+start,end+spill+u);close(d,u+gap);
       assert(gap>=0&&spill>=0&&u>=0&&end<=p.capacity);
     }
     const raw=replay.csv(result,p,{station:"N'Guigmi",record:"E71-E74"});
     assert.equal(raw.trim().split('\r\n').length,1+204*Object.values(result).filter(Boolean).length);
   }
 }
}
console.log('Matched JS to 396 historical tests, 72 source changes and 132 dry-gap bounds.');
