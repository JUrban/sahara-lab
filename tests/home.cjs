/* Exercise the exact home script with inputs and event handlers in a minimal DOM.
 * This is a behavioural test. For a rendering engine, see browser.py. */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const S = require('../docs/assets/sequence.js');
const root = path.join(__dirname, '../docs');
const page = fs.readFileSync(path.join(root,'index.html'),'utf8');
const nodes = {}, downloads=[];
class Element {
  constructor(id, data={}){
    this.id=id;
    Object.assign(this,data);
  }
  set innerHTML(markup){
    this.markup=markup;
    for (const [source] of markup.matchAll(/<input [^>]+>/g)){
      const kv=Object.fromEntries(Array.from(source.matchAll(/(\w+)="([^"]*)"/g),m=>[m[1],m[2]]));
      assert(kv.min && kv.max && kv.id,source);
      nodes[kv.id]=new Element(kv.id,kv);
    }
  }
  get innerHTML(){return this.markup;}
  get valueAsNumber(){return this.value===''?NaN:Number(this.value);}
  get validity(){return {valid:this.valueAsNumber>=Number(this.min)&&this.valueAsNumber<=Number(this.max)};}
  click(){downloads.push(this);}
  remove(){}
}
for(const [,id] of page.matchAll(/ id="([^"]+)"/g))nodes[id]=new Element(id);
const get=id=>nodes[id];
const options=Array.from(page.matchAll(/<option value="([WD]{8})"/g),m=>m[1]);
assert.deepEqual(options.slice().sort(),Object.values(S.examples).sort());
get('order').value=options[0];
const document={getElementById:get,createElement:s=>new Element(s),body:{appendChild(){}}};
const context={
  document,window:{SaharaWater:S},Blob,
  URL:{createObjectURL:blob=>blob,revokeObjectURL:()=>{}},
  setTimeout:f=>f()
};
vm.runInNewContext(fs.readFileSync(path.join(root,'assets/home.js'),'utf8'),context);
function check(id,expected){
  const n=get(id);
  assert.match(n.innerHTML||n.textContent,expected);
}
assert.equal(get('experiment').hidden,false);
assert.equal(get('output').hidden,false);
check('metrics',/5 \/ 8/);
check('metrics',/13,500/);
check('allorders',/1 of 70 orders/);
for(const value of options){
  get('order').value=value;get('order').onchange();
  const result=S.simulate(value);
  check('metrics',new RegExp(result.met+' / 8'));
  assert.equal(get('yeargraph').innerHTML.split('class="bar"').length-1,8);
  assert.equal(get('yeartable').innerHTML.split('<tr>').length-1,9);
  get('download').onclick();
}
function edit(id,amount){const n=get('v-'+id);n.value=amount;n.oninput();}
for(const key of S.fields){
  for(const value of ['',-1,Number(get('v-'+key).max)+1]){
    edit(key,value);
    assert.equal(get('output').hidden,true);
    assert.equal(get('yeartable').hidden,true);
    assert.equal(get('download').disabled,true);
    assert.equal(get('alldownload').disabled,true);
    check('message',/Enter /);
  }
  edit(key,S.base[key]);
  assert.equal(get('message').textContent,'');
}
edit('initial',5100);check('message',/exceed storage/);
edit('initial',0);edit('wet',49);check('message',/at least as much rain/);
edit('wet',150);edit('garden',.5);check('allorders',/70 of 70/);
get('reset').onclick();
assert.equal(get('order').value,S.examples.clustered);
check('metrics',/13,500/);assert.equal(get('alldownload').disabled,false);
get('alldownload').onclick();
(async()=>{
  assert.equal(downloads.length,options.length+1);
  for(const [i,d] of downloads.entries()){
    const raw=await d.href.text();
    if(i<options.length){
      assert.equal(raw,S.csv(S.base,options[i]));
      assert.equal(d.download,'sahara-'+options[i]+'.csv');
    }else{
      const rows=raw.trim().split('\r\n').map(t=>t.split(','));
      assert.equal(d.download,'sahara-70-orders.csv');
      assert.equal(rows.length,71);
      assert.equal(new Set(rows.map(r=>r[0])).size,71);
      for(const row of rows.slice(1)){
        assert.equal(row.length,rows[0].length);
        const {met,gap}=S.simulate(row[0]);
        assert.equal(Number(row[1]),met);
        assert.equal(Number(row[2]),gap);
      }
    }
  }
  console.log('Home controls, range guards, error recovery, plots and CSV exports passed.');
})().catch(err=>{console.error(err);process.exitCode=1;});
