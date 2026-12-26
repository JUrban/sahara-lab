/* Timing lab. Use a common integer scale for precipitation and for demand / 24. */
(function(host){
  'use strict';
  const standard=Object.freeze({area:100,recover:75,capacity:5000,target:12000,
    profile:'summer',event:'net',initial:'periodic'});
  const unit=24000, names='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
  const limits={area:[1,100000],recover:[0,100],capacity:[0,100000000],target:[1,100000000]};
  const sum=values=>values.reduce((a,b)=>a+b,0);
  const litres=v=>v/unit;
  function check(p){
    for(const name of Object.keys(limits)){
      const [lo,hi]=limits[name],x=p[name];
      if(!Number.isSafeInteger(x)||x<lo||x>hi)throw new RangeError('Check '+({area:'roof area',recover:'collected share',capacity:'usable storage',target:'annual demand'}[name])+'. Enter a whole number from '+lo+' to '+hi+'.');
    }
    if(!['summer','winter','flat'].includes(p.profile)||!['net','rain_first','demand_first'].includes(p.event)||
       !['periodic','empty'].includes(p.initial))throw new Error('Select one of the listed schedules.');
  }
  function requirements(q,d,rule){
    if(sum(q)<sum(d))return null;
    let change=[];
    for(let i=0;i<12;i++){
      if(rule==='net')change.push(q[i]-d[i]);
      else if(rule==='rain_first')change.push(q[i],-d[i]);
      else change.push(-d[i],q[i]);
    }
    let low=0,depth=0;
    for(const amount of change.concat(change)){
      low=Math.max(0,low-amount);
      depth=Math.max(low,depth);
    }
    return depth/unit;
  }
  function solve(station,p=standard){
    check(p);
    const q=station.p.map(v=>24*v*p.area*p.recover);
    const d=q.map((v,i)=>{
      const peak=p.profile==='summer'?i>=5&&i<=8:i===0||i===1||i===10||i===11;
      return p.target*1000*(p.profile==='flat'?2:peak?4:1);
    });
    const cap=p.capacity*unit;
    function year(start){
      let level=start,served=0,met=0,spill=0;
      const rows=[];
      for(let i=0;i<12;i++){
        const opening=level;
        let before=p.event==='demand_first'?opening:opening+q[i];
        if(p.event==='rain_first')before=Math.min(before,cap);
        const use=Math.min(d[i],before);
        level=p.event==='rain_first'?before-use:Math.min(cap,opening+q[i]-use);
        const overflow=opening+q[i]-use-level;
        served+=use;
        met+=+(use===d[i]);
        spill+=overflow;
        rows.push([names[i],...[opening,q[i],d[i],use,d[i]-use,overflow,level].map(litres)]);
      }
      return {start:litres(start),end:level,served:litres(served),met,spill:litres(spill),rows};
    }
    const periodic=p.initial==='periodic';
    const opening=periodic?year(sum(q)>=sum(d)?cap:0).end:0;
    const r=year(opening);
    if(periodic&&r.end!==opening)throw new Error('Cycle failed to close.');
    const minimum=requirements(q,d,p.event);
    const total=litres(sum(q));
    return {...r,end:litres(r.end),total,minimum,missing:p.target-r.served,station};
  }
  function csv(results,p){
    const out=[['station','city','month','opening_l','collection_l','target_l','served_l','unmet_l',
      'spill_l','closing_l','cyclic_minimum_l','area_m2','recovery_percent','capacity_l','target_l_annual',
      'schedule','order','opening_mode','review','source']];
    for(const r of results){
      for(const row of r.rows)out.push([r.station.id,r.station.city,...row,r.minimum??'',...Object.keys(standard).map(k=>p[k]),
        r.station.review,'Sahara Lab calculation based on JMA ClimatView normals, 1991–2020']);
    }
    return out.map(row=>row.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(',')).join('\r\n')+'\r\n';
  }
  function init(){
    const el=id=>document.getElementById(id);
    const f=n=>n.toLocaleString('en-GB',{maximumFractionDigits:2});
    let pair,results,params;
    const headers=['Month','Start','In','Due','Used','Unmet','Spill','End'];
    function update(newPair){
      if(newPair)pair=newPair;
      const p={};
      for(const k of Object.keys(standard))p[k]=k in limits?el(k).valueAsNumber:el(k).value;
      const error=el('rooferror');
      try{
        check(p);
        results=[solve(pair.a,p),solve(pair.b,p)];
      }catch(e){
        error.hidden=false;error.textContent=e.message;
        el('savebalances').disabled=true;
        for(const k of ['roofresults','roofnote','leveldetail'])el(k).hidden=true;
        return;
      }
      error.hidden=true;el('savebalances').disabled=false;
      params=p;
      for(const k of ['roofresults','roofnote','leveldetail'])el(k).hidden=false;
      const heading=(r,i)=>'<span class="dot-'+(i?'b':'a')+'">'+(i?'B':'A')+'</span> '+r.station.city;
      const summary=(r,i)=>{
        const m=r.minimum==null?'Annual inflow is '+f(p.target-r.total)+' L below use. No tank can cover that every year.':
           'Minimum usable storage for this repeated calendar is '+f(r.minimum)+' L.';
        return '<article><h3>'+heading(r,i)+'</h3><p class="delivered">'+f(r.served)+' L <small>of '+f(p.target)+' L supplied</small></p>'+
          '<div class="roofmeter" aria-hidden="true"><span style="width:'+(r.served*100/p.target)+'%"></span></div>'+
          '<p>'+r.met+' of 12 months met in full. '+f(r.missing)+' L unmet.</p><p>Collected '+f(r.total)+' L. Overflow '+f(r.spill)+' L. Started with '+f(r.start)+' L and ended with '+f(r.end)+' L.</p>'+
          '<p>'+m+'</p>'+(r.station.review?'<p class="checksource">'+r.station.review+'</p>':'')+'</article>';
      };
      el('roofresults').innerHTML=results.map(summary).join('');
      const note={net:'This month’s rain can meet demand directly before the tank overflows.',
        rain_first:'The whole month’s rain enters the tank. Any overflow is lost before water is drawn.',
        demand_first:'The whole month’s withdrawal falls due before any of its rain arrives.'};
      el('roofnote').textContent=note[p.event]+' '+(p.initial==='periodic'?'Opening stock comes from the previous identical cycle.':'The tank starts empty. The minimum for a settled system may still leave a first-year gap.')+' Displayed litres are rounded to two decimal places at most.';
      el('roofledger').innerHTML=results.map((r,i)=>'<div tabindex="0" role="region" aria-label="Monthly tank balance for '+r.station.city+'" class="scrollable"><table><caption>'+heading(r,i)+' · litres</caption><thead><tr>'+
        headers.map(x=>'<th scope="col">'+x+'</th>').join('')+'</tr></thead><tbody>'+
        r.rows.map(([month,...v])=>'<tr><th scope="row">'+month+'</th>'+v.map(x=>'<td>'+f(x)+'</td>').join('')+'</tr>').join('')+
        '</tbody></table></div>').join('');
    }
    for(const k of Object.keys(standard))el(k).addEventListener('input',()=>update());
    el('resetroof').addEventListener('click',()=>{
      for(const k of Object.keys(standard))el(k).value=String(standard[k]);
      update();
    });
    el('savebalances').addEventListener('click',()=>{
      const a=document.createElement('a');
      a.download='roof-'+pair.a.id+'-'+pair.b.id+'.csv';
      a.href=URL.createObjectURL(new Blob(['\ufeff',csv(results,params)],{type:'text/csv;charset=utf-8'}));
      a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000);
    });
    el('cistern').hidden=el('rooflink').hidden=false;
    return update;
  }
  const api={standard,solve,csv,init};
  if(typeof module!=='undefined'&&module.exports)module.exports=api;else host.SaharaRoof=api;
})(globalThis);
