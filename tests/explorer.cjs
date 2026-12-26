const assert=require('node:assert/strict');
const fixtures=require(process.argv[2]+'/fixtures.json');
class Element {
 constructor(){this.value="";this.listeners={};this.textContent='';this.children=[];this.style={};this.hidden=false;this.dataset={};}
 get valueAsNumber(){return Number(this.value)}
 get validity(){return {valid:this.value!=='' && this.valueAsNumber>=this.min && this.valueAsNumber<=this.max}}
 append(...args){this.children.push(...args)}
 replaceChildren(){this.children=[];this.textContent=''}
 addEventListener(name,handler){this.listeners[name]=handler}
 setAttribute(k,v){this[k]=v}
}
const els={};
const doc=new Element();
global.document=doc;
const cards=fixtures.map(f=>Object.assign(new Element(),{dataset:f,textContent:f.text}));
const chapters=Array.from({length:12},(_,i)=>({querySelector:selector=>selector==='.intro'?{textContent:fixtures[i*6].intro}:cards.slice(i*6,i*6+6).find(x=>!x.hidden)}))
cards.forEach(card=>{card.closest=()=>chapters[card.dataset.group]})
doc.querySelectorAll=q=>q==='.cat'?chapters:cards;
doc.getElementById=id=>els[id]||(els[id]=new Element());
doc.createElement=()=>new Element();
const {cases}=require(process.argv[2]+'/built.js');
const filter=(k,v)=>{els[k].value=v;els[k].listeners.input();return cards.filter(x=>!x.hidden).length};
assert.equal(filter('stage','Start'),19);
assert.equal(filter('stage','Trial'),40);
assert.equal(filter('stage','Reject'),8);
assert.equal(filter('stage','Model'),5);
els.resetF.onclick();
assert.equal(filter('cost','A'),12);
els.resetF.onclick();
assert.equal(filter('theme','0'),6);
assert.equal(filter('theme','11'),6);
assert.equal(filter('stage','Reject'),1);
els.resetF.onclick();
const ids=()=>cards.map((e,i)=>e.hidden?0:i+1).filter(Boolean);
assert.equal(filter('q','fog'),2);assert.deepEqual(ids(),[37,38]);
assert.equal(filter('q','FoGgArA'),1);assert.deepEqual(ids(),[26]);
assert.equal(filter('q','desalination'),5);assert.deepEqual(ids(),[41,48,51,63,66]);
for(const q of ['desalinated','reverse osmosis','desalting','RO']){assert.equal(filter('q',q),5);assert.deepEqual(ids(),[41,48,51,63,66])}
assert.equal(filter('q','desalinated farms'),1);assert.deepEqual(ids(),[48]);
assert(filter('q','zai')>0);assert.deepEqual(ids(),[8]);assert.equal(filter('q','zaï'),1)
assert.equal(filter('q','FMNR'),1);assert.deepEqual(ids(),[1]);
assert.equal(filter('q','half moon'),1);
assert.equal(filter('q','printed'),1);assert.deepEqual(ids(),[59]);
assert.equal(filter('q','robot'),1);assert.deepEqual(ids(),[58]);
assert.equal(filter('q','dew'),1);assert.deepEqual(ids(),[39]);
assert.equal(cards[52].dataset.cost,'D');

assert.equal(filter('q','zzzzzz'),0);
els.resetF.onclick();assert.equal(els.found.textContent,'72 of 72 proposals');
assert.equal(els.tabs.children.length,12);
let tests=0;
for(const [i,m] of cases.entries()){
 els.tabs.children[i].onclick();assert.equal(els.fields.children.length,m.inputs.length);
 for (const [j,vals] of Object.values(m.presets).entries()){
  els.presets.children[j].onclick();assert.equal(m.inputs.length,vals.length);
  assert(els.results.children.length>=5);assert(!JSON.stringify(m.calc(vals)).match(/NaN|Infinity|undefined/));
  ++tests;
 }
 const input=els.fields.children[0].children[0];input.value='';input.oninput();assert(els.results.textContent.startsWith('Check'));
 input.value=-500000;input.oninput();assert(els.results.textContent.startsWith('Check'));els.resetL.onclick();assert(els.results.children.length>=5);
}
console.log(tests,'presets, all controls, filters and missing inputs passed in a simulated DOM.')
for(let i=0;i<cases.length;i++){
 els.tabs.children[i].onclick();els.resetL.onclick();
 const field=els.fields.children[0].children[0];
 field.value=String(2+i);field.oninput();
}
for(let i=0;i<cases.length;i++){els.tabs.children[i].onclick();assert.equal(els.fields.children[0].children[0].value,String(2+i))}
els.tabs.children[0].onclick();els.resetL.onclick();
assert.equal(els.fields.children[0].children[0].value,90000);
els.tabs.children[2].onclick();assert.equal(els.fields.children[0].children[0].value,'4');
console.log('Tab switching preserves inputs across all twelve calculators. Reset is isolated.');
const d=j=>cases[j].inputs.map(i=>i[1]);
const val=(j,v,k)=>cases[j].calc(v)[0][k][1];
assert.equal(val(0,d(0),2),'33.75 km³');assert.equal(val(0,d(0),3),'41.25 km³');
assert.equal(val(0,d(0),4),'1,028');assert.equal(val(0,d(0),7),'$35.819bn');
assert.equal(val(1,d(1),2),'75 ha');assert.equal(val(1,cases[1].presets['Annual limit'],5),'1.037 million m³');
assert.equal(val(2,d(2),4),'50 ha');assert.equal(val(2,cases[2].presets['Dry season'],4),'10 ha');
assert.equal(val(3,d(3),2),'4,672');assert.equal(val(4,d(4),5),'$1m');assert.equal(val(5,d(5),2),'8 t');
assert.equal(val(6,d(6),1),'70 Mt');assert.equal(val(7,d(7),5),'26 / 243');
assert.equal(val(8,d(8),0),'72 / 72');assert.equal(val(9,d(9),3),'1,291.5 km²');
for(let j of [0,2,3,4,5,6,7,8,9,10,11]){
 let v=d(j);for(let z=0;z<v.length;z++){
   const val=v.slice();val[z]=cases[j].inputs[z][2];const out=cases[j].calc(val);
   assert(!JSON.stringify(out).match(/NaN|Infinity|undefined/));
 }
}
console.log('Reference values and minimum-bound tests passed.');


const forest=cases[0].presets['1% woodland'];
assert.equal(val(0,forest,2),'135 km³');
assert.equal(val(0,forest,6),'610.453 TWh');assert.equal(val(0,forest,7),'$143.277bn');assert.equal(val(0,forest,9),'15,000')
assert.equal(val(3,cases[3].presets['2022 rate'],5),'2.44×')
assert.equal(val(4,d(4),0),'1,300 ha');assert.equal(val(4,d(4),1),'$30,000');assert.equal(val(4,d(4),3),'$233,328')
assert.equal(val(4,d(4),7),'$1,282');assert.equal(val(4,cases[4].presets['90% qualify'],7),'$855')
assert.equal(val(4,cases[4].presets['30% qualify'],7),'$2,564')
assert.equal(val(1,d(1),3),'375,000 m³')
for(const [a,n] of [[45,72],[50,63],[60,54],[75,45],[219,0]])assert.equal(val(8,[a,0,0,0],0),n+' / 72')
assert.equal(val(8,[45,0,0,0],1),'45 ha')
assert.equal(val(8,[45,0,0,10],1),'40.5 ha')
assert.equal(val(8,[25,-20,20,10],1),'27 ha')
assert.equal(val(8,[25,-20,20,10],5),'240 m³')
assert.equal(val(8,[25,-20,20,10],6),'9,000 m³')
assert.throws(()=>cases[1].calc([3285000,28571,6000,60,90,25,0,.4]),/cool season/)
console.log('Revised regrowth, fog, sparse cover, woodland and reserve scenarios verified.')
const site=(nm,row)=>val(10,cases[10].presets[nm],row);
const pipe=(nm,row)=>val(11,cases[11].presets[nm],row);
for (const [preset,area,net,short] of [['100,000 gardens','4,000 km²','7,500 m³','0 m³'],['Low runoff','2,000 km²','3,000 m³','300 million m³'],['Dry year','1,000 km²','1,500 m³','450 million m³'],['Rainless','0 ha','0 m³','600 million m³'],['12-site pilot','48 ha','7,500 m³','0 m³'],['Dry pilot','12 ha','1,500 m³','54,000 m³']]){
 assert.equal(site(preset,5),area);assert.equal(site(preset,2),net);assert.equal(site(preset,7),short)
}
assert.equal(site('100,000 gardens',0),'100,000 km²');
assert.equal(site('100,000 gardens',8),'$2.5bn');assert.equal(site('$100k per site',8),'$10bn');
assert.equal(site('Dry year',3),'37.5 mm');assert.equal(site('12-site pilot',8),'$300,000');assert.equal(site('12-site pilot',9),'$600,000');
assert.equal(pipe('10% with losses',3),'12.6 million m³');assert.equal(pipe('10% with losses',5),'8.4 km²');
for(const [name,r] of [['sparse','373.333 km²'],['intermediate','186.667 km²'],['woodland','93.333 km²']])assert.equal(pipe('Full flow · '+name,5),r);
assert.equal(pipe('No surplus',5),'0 km²');assert.equal(pipe('10% · woodland',5),'9.333 km²');
for(let [query,expected] of [['Yatir',[6]],['Israeli',[6,18,49]],['liman',[11]],['Tunisian',[10]],['oasis avdat',[18]],['Arava',[48]],['Shafdan',[49]]]){
 filter('q',query);assert.deepEqual(ids(),expected);
}
for (const index of [10,11,8,10]){
 doc.listeners.click({target:{closest:()=>({dataset:{calc:String(index)}})}});
 assert.equal(els.labTitle.textContent,cases[index].title)
}
const num=els.fields.children[0].children[0];num.value='2.5';num.oninput();assert(els.results.textContent.includes('whole number'));
assert.equal(pipe('10% · intermediate',5),'18.667 km²');assert.equal(pipe('10% · sparse',5),'37.333 km²');assert.equal(tests,54);
console.log('Verified oasis and pipeline scenarios, whole-site checks, regional search results and field example shortcuts.');
