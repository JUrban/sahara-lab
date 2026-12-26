/* Illustrative initial study budgets. All amounts computed in integer cents. */
(function (host) {
  'use strict';
  function rates(quantity,price) {
    const q=String(quantity).trim(), p=String(price).trim();
    if(!/^\d+$/.test(q)||Number(q)>1000000)
      throw new Error("Use a whole quantity between 0 and 1,000,000.");
    if(!/^(?:\d+(?:\.\d{0,2})?|\.\d{1,2})$/.test(p)||Number(p)>1000000)
      throw new Error("Use a unit price from 0 to 1,000,000 with at most two decimals.");
    const cents=Math.round(Number(p)*100);
    return {quantity:Number(q),price:cents,subtotal:Number(q)*cents};
  }
  function cost(rows) {
    const items=rows.map(r=>({...rates(r.quantity,r.price),label:r.label}));
    const total=items.reduce((v,row)=>v+row.subtotal,0);
    if(!Number.isSafeInteger(total))throw new Error("Choose a smaller quantity or price.");
    return {items,total};
  }
  function csv(n,rows) {
    const {items,total}=cost(rows);
    function quote(s){return '"'+s.replace(/"/g,'""')+'"';}
    const dec=x=>(x/100).toFixed(2);
    return ['study,item_and_unit,quantity,rate_usd,subtotal_usd',
            ...items.map(x=>[n,quote(x.label),x.quantity,dec(x.price),dec(x.subtotal)].join(',')),
            n+',Study total (illustrative),,,'+dec(total)].join('\r\n')+'\r\n';
  }
  const tokens=t=>t.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().match(/[\p{Letter}\p{Number}]+/gu)||[];
  const variants=[
    ['desal','desalinated','desalination','desalting','desalt'],
    ['fmnr','regrowth','regeneration'],['oasis','oases'],
    ['fog','fogs','foggy'],['qanat','foggara','foggaras','khettara']
  ];
  function matches(row,term,group,stage){
    if(group&&row.group!==group||stage&&row.stage!==stage)return false;
    if(!term.trim())return true;
    if(/^\d{1,2}$/.test(term.trim()))return row.number===term.trim().padStart(2,'0');
    const words=tokens(term);
    return Boolean(words.length) && words.every(t=>{
      let forms=variants.find(group=>group.includes(t));
      if(!forms)forms=t.length<=3?[t]:[t,t.endsWith('s')?t.slice(0,-1):t+'s'];
      return forms.some(part=>row.words.has(part));
    });
  }
  if(typeof module!=='undefined'&&module.exports){module.exports={rates,cost,csv,tokens,matches};return;}
  const id=k=>document.getElementById(k);
  const format=cents=>(cents/100).toLocaleString('en-US',{minimumFractionDigits:cents%100?2:0,maximumFractionDigits:2});
  function download(s,n){
    const a=document.createElement('a');
    const ref=URL.createObjectURL(new Blob(['\ufeff'+s],{type:'text/csv;charset=utf-8'}));
    a.download='sahara-study-'+n+'.csv';a.href=ref;
    document.body.append(a);a.click();a.remove();
    setTimeout(()=>URL.revokeObjectURL(ref),4000);
  }
  function edit(e,row){
    if(e.dataset.ready)return;
    e.dataset.ready='true';
    const button=e.querySelector('.export'), feedback=e.querySelector('.feedback');
    const inputs=Array.from(e.querySelectorAll('tbody tr')).map(tr=>{
      const label=tr.querySelector('th').textContent;
      function input(key,description){
        const cell=tr.querySelector('[data-'+key+']');
        const field=document.createElement('input');
        field.type='number';field.min='0';field.max='1000000';field.step=key==='qty'?'1':'0.01';
        field.inputMode=key==='qty'?'numeric':'decimal';
        field.value=field.defaultValue=cell.dataset[key];
        field.setAttribute('aria-label',description+' for '+label+' in study '+row.number);
        field.required=true;
        field.addEventListener('input',update);
        cell.replaceChildren(field);
        return field;
      }
      return {label,qty:input('qty','Quantity'),price:input('price','Price in USD per unit'),result:tr.querySelector('.amount')};
    });
    const values=()=>inputs.map(r=>({label:r.label,quantity:r.qty.value,price:r.price.value}));
    function update(){
      let valid=true,total=0;
      for(const a of inputs) {
        try {
          const r=rates(a.qty.value,a.price.value);
          total+=r.subtotal;
          a.result.textContent=format(r.subtotal);
        }catch(err){
          if(valid)feedback.textContent=err.message;
          valid=false;
          a.result.textContent='—';
        }
      }
      button.disabled=!valid;
      const result=valid?'$'+format(total):'Check inputs';
      e.querySelector('.sum').textContent=result;
      e.querySelector('.subtotal').textContent=result;
      if(valid){
        const delta=total-row.original*100;
        feedback.textContent=delta?'Your version is $'+format(Math.abs(delta))+(delta>0?' above':' below')+
          ' the original $'+format(row.original*100)+'.':'The total matches the original study budget.';
      }
    }
    e.querySelector('.reset').onclick=()=>{
      inputs.forEach(a=>{a.qty.value=a.qty.defaultValue;a.price.value=a.price.defaultValue;});update();
    };
    button.onclick=()=>download(csv(row.number,values()),row.number);
    update();e.querySelector('.editor').hidden=false;
  }
  const rows=Array.from(document.querySelectorAll('.estimate')).map(e=>{
    const row={element:e,number:e.id.slice(5),group:e.dataset.group,stage:e.dataset.stage,original:Number(e.dataset.total),
      words:new Set(tokens(e.querySelector('.study-title').textContent+' '+e.querySelector('.studybody p').textContent))};
    e.addEventListener('toggle',()=>{if(e.open)edit(e,row);});
    if(e.open)edit(e,row);
    return row;
  });
  const term=id('studyTerm'), group=id('studyGroup'), stage=id('studyStage'),sort=id('studySort');
  function filter(){
    let count=0;
    for(const row of rows){
      const ok=matches(row,term.value,group.value,stage.value);
      row.element.hidden=!ok;
      if(ok)count++;
    }
    id('matches').textContent=count+' of '+rows.length+' studies'+(count?'':' · Try clearing the filters.');
  }
  function order(){
    const weight=sort.value==='high'?-1:sort.value==='low'?1:0;
    const sorted=rows.slice().sort((a,b)=>weight*(a.original-b.original)||Number(a.number)-Number(b.number));
    id('ledger').append(...sorted.map(r=>r.element));filter();
  }
  function reset(){
    term.value=group.value=stage.value='';sort.value='number';order();
  }
  function target(){
    const row=rows.find(r=>'#'+r.element.id===host.location.hash);
    if(!row)return;
    if(row.element.hidden)reset();
    row.element.open=true;
    edit(row.element,row);
    row.element.scrollIntoView({block:'start'});
  }
  term.oninput=group.onchange=stage.onchange=filter;
  sort.onchange=order;id('clearStudy').onclick=reset;
  host.addEventListener('hashchange',target);
  id('studyControls').hidden=false;
  filter();target();
})(typeof window==='undefined'?globalThis:window);
