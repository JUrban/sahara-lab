/* Progressive enhancement only. The books and data do not depend on JS. */
(function () {
  'use strict';
  const S=window.SaharaWater;
  if (!S) return;
  const get=id=>document.getElementById(id);
  const fields={
    garden:'Garden area', extra:'Extra water per year', capacity:'Storage capacity',
    loss:'Annual loss from store', initial:'Starting store', hillside:'Catchment area',
    wet:'Rain in a wet year', dry:'Rain in a dry year',wetRunoff:'Wet-year runoff',
    dryRunoff:'Dry-year runoff',divert:'Share diverted',delivery:'Delivery efficiency'
  };
  const names=Object.keys(fields);
  const shown=names.slice(0,5);
  const format=(num,digits=0)=>num.toLocaleString('en-US',{maximumFractionDigits:digits});
  function control(k) {
    const min=(k==='garden'||k==='extra') ? '0.001':'0';
    const max=S.units[k]==='%' ? 100 : {ha:1e6,mm:1e4,'m³':1e10}[S.units[k]];
    return '<label for="v-'+k+'">'+fields[k]+' ('+S.units[k]+')</label>'+
      '<input type="number" step="any" min="'+min+'" max="'+max+'" id="v-'+k+'" value="'+S.base[k]+'" required>';
  }
  get('fields').innerHTML=shown.map(control).join('');
  get('otherfields').innerHTML=names.slice(5).map(control).join('');
  const el=k=>get('v-'+k);
  const params=()=>Object.fromEntries(names.map(k=>[k,el(k).valueAsNumber]));
  const order=()=>get('order').value;
  const metric=(title,val)=>'<div><strong>'+val+'</strong><span>'+title+'</span></div>';
  function bars(rows){
    return rows.map(r=>'<div class="bar"><span>'+format(100*r.used/r.demand,1)+'%</span>'+
      '<div><i style="height:'+(100*r.used/r.demand)+'%"></i></div>'+
      '<b>'+r.year+' '+r.type+'</b></div>').join('');
  }
  function table(rows){
    const labels={rain:'Rain, mm',start:'Start',loss:'Loss',incoming:'Supply',demand:'Need',used:'Met',
      shortfall:'Gap',end:'End',excess:'Spill'};
    return '<div class="scrollable" tabindex="0" role="region" aria-label="Annual results"><table>'+
      '<caption>Annual balance in m³ available to plants. Rain in mm. Values rounded for display.</caption>'+
      '<thead><tr><th scope="col">Year</th>'+
      Object.values(labels).map(k=>'<th scope="col">'+k+'</th>').join('')+'</tr></thead><tbody>'+
      rows.map(row=>'<tr><th scope="row">'+row.year+' '+row.type+'</th>'+
        Object.keys(labels).map(k=>'<td>'+format(row[k],2)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>';
  }
  function update(){
    let error='';
    try{
      const k=names.find(k=>!el(k).validity.valid||!Number.isFinite(el(k).valueAsNumber));
      if(k)throw new Error('Enter '+fields[k].toLowerCase()+' between '+el(k).min+' and '+el(k).max+'.');
      const p=params(), path=order(), s=S.simulate(path,p), all=S.all(p);
      const area=S.maxArea(path,p);
      get('metrics').innerHTML=metric('Years fully supplied',s.met+' / 8')+
        metric('Total shortfall · m³',format(s.gap,2))+
        metric('Maximum area · ha',area>0 && area<.005 ? '<0.005' : format(area,2));
      get('yeargraph').innerHTML=bars(s.rows);
      get('yeartable').innerHTML=table(s.rows);
      get('allorders').textContent='The garden gets all the water it needs in '+all.full+
        ' of 70 orders. Across them, total shortfall ranges from '+format(all.best.gap,2)+
        ' to '+format(all.worst.gap,2)+' m³. Maximum area assumes this selected order and full supply every year.';
    }catch(e){error=e.message;}
    get('message').textContent=error;
    get('output').hidden=get('yeartable').hidden=get('download').disabled=get('alldownload').disabled=Boolean(error);
  }
  function save(content,name){
    const item=document.createElement('a');
    const url=URL.createObjectURL(new Blob(['\ufeff'+content],{type:'text/csv;charset=utf-8'}));
    item.href=url;item.download=name;document.body.appendChild(item);item.click();item.remove();
    setTimeout(()=>URL.revokeObjectURL(url),4000);
  }
  function allCsv(p){
    return ['order,met_years,gap_m3,supply_m3,spill_m3,loss_m3,end_m3,longest_shortfall_run,'+names.join(','),
      ...S.all(p).paths.map(t=>[t.order,t.met,t.gap,t.supply,t.spill,t.lost,t.end,t.longest,...names.map(k=>p[k])].join(','))
    ].join('\r\n')+'\r\n';
  }
  get('download').onclick=()=>save(S.csv(params(),order()),'sahara-'+order()+'.csv');
  get('alldownload').onclick=()=>save(allCsv(params()),'sahara-70-orders.csv');
  get('reset').onclick=()=>{
    names.forEach(k=>{el(k).value=S.base[k];});
    get('order').value=S.examples.clustered;update();
  };
  get('order').onchange=update;
  names.forEach(k=>{el(k).oninput=update;});
  get('experiment').hidden=false;
  update();
})();

