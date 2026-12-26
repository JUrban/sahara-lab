'use strict';
const fs=require('node:fs');
const assert=require('node:assert/strict');
const {cost,csv,tokens,rates,matches}=require('../docs/assets/studies.js');
assert.deepEqual(rates(3,'0.57'),{quantity:3,price:57,subtotal:171});
assert.equal(rates('1000000',1000000).subtotal,100000000000000);
assert.equal(rates('00003','.1').subtotal,30);
for(const v of [-1,NaN,Infinity,1000001,'1e9','1,000','']){
  assert.throws(()=>rates(1,v));assert.throws(()=>rates(v,1));
}
assert.throws(()=>rates(1.1,1));assert.throws(()=>rates(1,'0.543'));
assert.equal(csv("03",[{label:'Measure "root", per hour',quantity:2,price:1.69}]),
  'study,item_and_unit,quantity,rate_usd,subtotal_usd\r\n03,"Measure ""root"", per hour",2,1.69,3.38\r\n03,Study total (illustrative),,,3.38\r\n');
const sample={number:'05',stage:'Trial',group:'1',words:new Set(tokens('Îles, foggara and desalting.'))};
assert(matches(sample,'iles desalination','',''));
assert(!matches(sample,'fog','',''));
assert(!matches(sample,'','2','Trial'));
assert(matches(sample,'5','1','Trial'));
assert(!matches(sample,'5','1','Start'));
assert(!matches(sample,'3','1','Trial'));
const records=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
let count=0;
for(const rec of records){
  assert.equal(cost(rec.rows).total,rec.total*100);
  assert(csv(rec.number,rec.rows).includes('Study total (illustrative),,,'+rec.total+'.00'));
  const rows=rec.rows.map(x=>({...x,quantity:Number(x.quantity)+1}));
  const ratesTotal=rec.rows.reduce((s,v)=>s+Number(v.price),0);
  assert.equal(cost(rows).total,(rec.total+ratesTotal)*100);
  count+=rows.length;
}
console.log(records.length+' study estimates and '+count+' rows passed unit-price, export and quantity checks.');
