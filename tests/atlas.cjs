const assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const api=require('../docs/assets/atlas.js');
const page=fs.readFileSync(path.join(__dirname,'../docs/atlas.html'),'utf8');
const points=page.match(/<script type="application\/json" id="points">(.+?)<\/script>/)[1];
const all=JSON.parse(points),rows=require('../data/stations.json').stations;
const same=(a,b)=>assert(Math.abs(a-b)<1e-9);
assert.equal(all.length,51);
for(const s of all){
  const r=rows.find(k=>k.id===s.id);
  assert.deepEqual(s.p,r.normal_p_mm.map(x=>Math.round(10*x)));
  assert.deepEqual(s.t,r.normal_t_c.map(x=>Math.round(10*x)));
  assert.equal(s.review,r.review||'');
}
let count=0,active=0,doubt=0;
for(let i=0;i<all.length;i++) for(let j=i;j<all.length;j++){
  const a=all[i], b=all[j];
  const x=api.compare(a,b),y=api.compare(b,a);
  same(x.overlap,y.overlap);same(x.ratio,y.ratio);
  const d=a.p.map((v,i)=>Math.abs(v/x.a.year-b.p[i]/x.b.year));
  same(x.overlap,100-50*d.reduce((a,b)=>a+b,0));
  assert.equal(x.quality,y.quality);
  if(i===j){same(x.overlap,100);continue}
  count++;active+=+x.close; doubt+=+(x.quality==='ambiguous');
  for(const u of ['depth','share','heat']){
    const img=api.chart(x,u);
    assert(!/NaN|Infinity|undefined/.test(img));assert.equal(img.match(/class="month"/g).length,12);
  }
  assert.equal(api.csv(x).trim().split('\r\n').length,13);
}
assert.deepEqual([count,active,doubt],[1275,50,12]);
let data={};
function get(id){
  if(!data[id])data[id]={textContent:'',addEventListener(t,f){this[t]=f},options:[{text:'mm'},{text:'°C'}],selectedIndex:0};
  return data[id];
}
get('points').textContent=points;
let preset={dataset:{points:'60135,61080'},addEventListener(t,f){this[t]=f}};
global.document={getElementById:get,querySelectorAll:()=>[preset]};
global.location={search:''};api.start();
assert.match(get('pair-stats').innerHTML,/6\.0%/);
assert.match(get('pairtable').innerHTML,/74\.1/);
preset.click();assert.match(get('pair-stats').innerHTML,/8\.5%/);
get('station-b').value='62680';get('station-b').change();
assert(!get('warning').hidden);assert.match(get('warning').textContent,/Verify May/);
global.location.search='?a=40190&b=40199&view=share';api.start();
assert.match(get('pairlink').href,/a=40190&b=40199&view=share/);
global.location.search='?a=__proto__&b=%3Ctest%3E&view=undefined';api.start();
assert.match(get('pairlink').href,/a=40190&b=61223&view=depth/);
console.log('Atlas displays, selections, CSV, precision and warnings passed for every pair.');

