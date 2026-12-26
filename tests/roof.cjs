const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const r=require('../docs/assets/roof.js');
const page=fs.readFileSync(path.join(__dirname,'../docs/atlas.html'),'utf8');
const all=JSON.parse(page.match(/<script type="application\/json" id="points">(.+?)<\/script>/)[1]);
const stations=Object.fromEntries(all.map(s=>[s.id,s]));
function file(name){
  // Python's standard reader handles quotes and commas within text fields.
  const input=path.join(__dirname,'../docs/data/roof-'+name+'.csv');
  const script='import json,csv,sys;print(json.dumps(list(csv.DictReader(open(sys.argv[1],encoding="utf8",newline="")))))';
  const raw=require('node:child_process').execFileSync(process.env.PYTHON||'python',['-c',script,input],{maxBuffer:4000000});
  return JSON.parse(raw.toString());
}
const cases=file('service');assert.equal(cases.length,2295);
for(const item of cases){
  const p={...r.standard,capacity:+item.capacity_l,profile:item.profile,event:item.order};
  const out=r.solve(stations[item.station],p);
  for(const [response,record] of [['start','opening_l'],['served','service_l'],['met','months_fully_served'],
                ['spill','annual_spill_l'],['missing','annual_shortfall_l']])assert.equal(out[response],+item[record]);
}
for(const item of file('limits')){
  for(const order of ['net','rain_first','demand_first']){
    const out=r.solve(stations[item.station],{...r.standard,profile:item.profile,event:order});
    const v=item[order+'_min_l'];
    assert.equal(out.minimum,v===''?null:+v);
  }
}
for(const p of [{capacity:-1},{target:0},{area:0},{area:NaN},{recover:101},{event:"invalid"},{target:0.5}]){
  assert.throws(()=>r.solve(all[0],{...r.standard,...p}));
}
for(const p of [{area:100000,recover:100,capacity:100000000,target:100000000},{recover:0},{capacity:0},{area:1,target:1}]){
  for(const s of all){
    const m=r.solve(s,{...r.standard,...p});
    assert(m.end===m.start&&m.missing>=0&&m.spill>=0);
    assert(Math.abs(m.served+m.spill-m.total)<1e-6);
  }
}
const fields={};
function el(id){
  if(!fields[id])fields[id]={hidden:true,textContent:'',innerHTML:'',addEventListener(t,f){this[t]=f},
    value:String(r.standard[id]??''),get valueAsNumber(){return Number(this.value)}};
  return fields[id];
}
global.document={getElementById:el};
const set=r.init();
const pair={a:stations['40190'],b:stations['61223']};
set(pair);
assert.match(el('roofresults').innerHTML,/8,805/);
assert.match(el('roofresults').innerHTML,/12,000 L/);
el('initial').value='empty';el('initial').input();
assert.match(el('roofresults').innerHTML,/3,135 L unmet/);
el('area').value='-1';el('area').input();assert(el('roofresults').hidden&&el('savebalances').disabled);
el('resetroof').click();assert(!el('roofresults').hidden&&!el('savebalances').disabled);
const ledger=r.csv([r.solve(pair.a),r.solve(pair.b)],r.standard).trim().split('\r\n');
assert.equal(ledger.length,25);assert(ledger.every(l=>l.split('","').length===20));
console.log('Cistern controls, site data, timing, file export and all 2,295 analytical service cases passed.');

