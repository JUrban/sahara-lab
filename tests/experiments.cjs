'use strict';
// Check every exported scenario against the site's actual code and data.
const assert=require('node:assert/strict');
const fs=require('node:fs');
const bounds=require('../docs/assets/water.js');
const valid=require('../docs/assets/field.js');
const load=path=>fs.readFileSync('docs/'+path,'utf8');
const data=JSON.parse(load('water.html').match(/id="cells">([^<]+)<\/script>/)[1]);
assert.equal(data.length,73);
assert.equal(data.reduce((s,e)=>s+e[4],0),518);
assert.equal(data.reduce((s,e)=>s+e[3],0),56075);
const rows=load('data/water-bounds.csv').trim().split(/\r?\n/).slice(1);
assert.equal(rows.length,1152);
const seen=new Set();
for(const line of rows){
  const values=line.split(',').map((v,i)=>i===2?v:Number(v));
  assert.equal(values.length,10);
  const input=values.slice(0,7);
  const {lower,upper,equal,threshold}=bounds(data,...input);
  seen.add(input.join('/'));
  assert.ok(Number.isFinite(threshold)&&Math.abs(threshold-values[7])<.00001);
  assert.deepEqual([lower,upper],values.slice(-2));
  assert.ok(lower<=equal && equal<=upper && upper<=518);
}
assert.equal(seen.size,1152);
for(const [d,p,f,lo,hi,eq] of [[100,100,100,48,443,358],[100,150,100,34,365,123],[75,150,50,16,162,46]]){
  const {lower,upper,equal}=bounds(data,25,10,'PST',d,15000,p,f);
  assert.deepEqual([lower,upper,equal],[lo,hi,eq]);
}
const ok={format:'sahara-lab/1',idea:'01',answers:Array(12).fill('Field notes')};
assert.ok(valid(ok));
for(const bad of [null,{},'record',...['00','73','1',1,['01']].map(idea=>({...ok,idea})),
  {...ok,format:'other'},...[[0],ok.answers.slice(1),Array(12).fill(0),Array(12).fill('x'.repeat(4001))].map(answers=>({...ok,answers}))]){
  assert.equal(valid(bad),false);
}
// Exercise the notebook through its real input, switch, restore and print handlers.
const vm=require('node:vm');
const stub=()=>({addEventListener(key,fn){this[key]=fn;}});
const els=Object.fromEntries(['which','status','proposal','save','restore','sheet','print'].map(k=>[k,stub()]));
const fields=Array.from({length:12},stub),paper=Array.from({length:12},stub);
els.sheet.querySelectorAll=s=>s==='textarea'?fields:paper;
els.which.options=['01','02','72'].map(value=>({value}));
const win=stub();
let replace=false;
win.confirm=()=>replace;
vm.runInNewContext(load('assets/field.js'),{location:{search:'?idea=72'},URLSearchParams,window:win,
  document:{getElementById:id=>els[id]}});
assert.equal(els.proposal.href,'ideas/72.html');
fields[0].value='Sample 1';
function switchTo(k){els.which.value=k;els.which.change();}
switchTo('02');assert.equal(fields[0].value,'');
fields[0].value='Sample 2';switchTo('72');
assert.equal(fields[0].value,'Sample 1');
win.beforeprint();assert.equal(paper[0].textContent,'Sample 1');
const open=text=>els.restore.change({target:{files:[{size:text.length,text:async()=>text}]}});
(async()=>{
  const text=JSON.stringify({...ok,idea:'02'});
  await open(text);assert.equal(fields[0].value,'Sample 1');
  replace=true;await open(text);assert.equal(fields[0].value,'Field notes');
  await open('broken');assert.match(els.status.textContent,/Could not/);
  assert.equal(fields[0].value,'Field notes');
  switchTo('72');assert.equal(fields[0].value,'Sample 1');
  console.log('Verified all 1,152 water scenarios and field notebook switching, restore and print.');
})().catch(err=>{console.error(err);process.exitCode=1;});

