'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const source=fs.readFileSync(path.join(__dirname,'../docs/evidence.html'),'utf8');
const rows=Array.from(source.matchAll(/<article class="audit" id="source-(\d+)" data-n="(\d+)" data-access="(\w+)" data-pages="([\d ]+)" data-cards="([\d ]*)">([^]*?)<\/article>/g),
  ([,id,n,access,pages,cards,markup])=>{
    assert.equal(id,n);
    return {id:'source-'+n,dataset:{n,access,pages,cards},textContent:markup.replace(/<[^>]+>/g,' '),
      scrollIntoView(){this.scrolled=true}};
  });
assert.equal(rows.length,85);
const ctrls=Object.fromEntries(['evidenceTerm','evidenceAccess','evidencePage','evidenceCard','evidenceCount','auditControls','clearEvidence'].map(id=>[id,{value:'',validity:{valid:true},addEventListener(type,cb){this[type]=cb}}]));
global.document={getElementById:id=>ctrls[id]||rows.find(x=>x.id===id),querySelectorAll:q=>q==='.audit'?rows:[]};
global.location={hash:''};
global.window={addEventListener(type,cb){this[type]=cb}};
require('../docs/assets/evidence.js');
const ids=()=>rows.filter(r=>!r.hidden).map(r=>+r.dataset.n);
function apply(field,value){const f=ctrls['evidence'+field];f.value=value;f.input();return ids()}
assert.equal(ids().length,85);
for(let i=1;i<=85;i++)assert.deepEqual(apply('Term',String(i).padStart(2,'0')),[i]);
assert.deepEqual(apply('Term','#7'),[7]);
assert(apply('Term','zai').includes(12));
assert(apply('Term','121 km2').includes(54));
assert.deepEqual(apply('Term','abcxyz'),[]);
ctrls.clearEvidence.click();
assert.deepEqual(apply('Card','41'),[38]);
assert.deepEqual(apply('Card','05'),[]);
assert.deepEqual(apply('Card','37'),[36,68]);
assert.deepEqual(apply('Page','23'),[36,68]);
assert.deepEqual(apply('Page','7'),[]);
global.location.hash='#source-14';
window.hashchange();
assert(rows[13].scrolled);
assert.equal(ids().length,85);
assert(apply('Access','partial').includes(12));
ctrls.evidencePage.validity.valid=false;
assert.deepEqual(apply('Page','1.5'),[]);
console.log('All 85 evidence entries, access levels, page and proposal references checked.');
