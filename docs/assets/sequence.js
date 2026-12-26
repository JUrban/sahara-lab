/* Sahara Lab. Annual water balance, in cubic metres available at roots.
   The orderings are an exhaustive sensitivity exercise, never a forecast. */
(function(host) {
  'use strict';
  const base = Object.freeze({hillside:100, garden:4, wet:150, dry:50, wetRunoff:20,
    dryRunoff:8, divert:50, delivery:75, extra:150, capacity:5000, loss:10, initial:0});
  const examples = Object.freeze({
    alternating:'WDWDWDWD', clustered:'WWWWDDDD', dryStart:'DDDDWWWW',
    split:'WWDDWWDD', longDry:'WDDDDWWW'
  });
  const units = {hillside:'ha',garden:'ha',wet:'mm',dry:'mm',wetRunoff:'%',dryRunoff:'%',divert:'%',
                  delivery:'%',extra:'mm',capacity:'m³',loss:'%',initial:'m³'};
  const fields = Object.keys(base);
  function range(p) {
    for(const k of fields){
      if(!Number.isFinite(p[k]) || p[k]<0 || (units[k]==='%' && p[k]>100)) throw new RangeError('Check '+k+'.');
    }
    if(!p.garden || !p.extra) throw new RangeError('Garden area and extra depth must be positive.');
    if(p.initial>p.capacity)throw new RangeError('Starting water cannot exceed storage capacity.');
    if(p.wet<p.dry) throw new RangeError('Use at least as much rain in the wet season as in the dry season.');
  }
  function simulate(order, p=base) {
    range(p);
    if(!/^[WD]{8}$/.test(order)) throw new Error('Provide exactly eight wet or dry seasons.');
    const demand=p.garden*10*p.extra;
    const rows=[];
    let level=p.initial, failure=0, gap=0, spill=0, lost=0, supply=0, streak=0, longest=0;
    for(const type of order) {
      const rain=type==='W'?p.wet:p.dry;
      const rate=type==='W'?p.wetRunoff:p.dryRunoff;
      const runoff=rain*p.hillside*10*rate/100;
      const captured=runoff*p.divert/100;
      const incoming=captured*p.delivery/100;
      const loss=level*p.loss/100;
      const available=level-loss+incoming;
      const used=Math.min(available,demand);
      const shortfall=demand-used;
      const end=Math.min(p.capacity,available-used);
      const excess=available-used-end;
      rows.push({year:rows.length+1,type,rain,runoff,captured,incoming,start:level,loss,demand,used,shortfall,end,excess});
      level=end; gap+=shortfall; spill+=excess; lost+=loss; supply+=incoming;
      if(shortfall>1e-7){failure++;streak++;longest=Math.max(longest,streak)}else streak=0;
    }
    return {rows, supply, demand:demand*order.length, gap, spill, lost, end:level, met:order.length-failure,longest};
  }
  function orders(w=4,d=4,s='') {
    if(!w&&!d)return [s];
    return [...(w?orders(w-1,d,s+'W'):[]),...(d?orders(w,d-1,s+'D'):[])];
  }
  function all(p=base){
    const paths=orders().map(order=>({order,...simulate(order,p)})).sort((a,b)=>a.gap-b.gap||a.order.localeCompare(b.order));
    return {paths, best:paths[0], worst:paths[paths.length-1], full:paths.filter(x=>x.met===8).length};
  }
  function maxArea(order,p=base){
    const sample=simulate(order,p);
    let lo=0,hi=(sample.supply+p.initial)/(order.length*10*p.extra);
    if(!hi)return 0;
    for(let n=0;n<46;n++){
      const garden=(lo+hi)/2;
      if(simulate(order,{...p,garden}).met===order.length)lo=garden;
      else hi=garden;
    }
    return lo;
  }
  function csv(p,order){
    const result=simulate(order,p);
    const columns=Object.keys(result.rows[0]);
    const round=n=>typeof n==='number'?Number(n.toFixed(7)):n;
    return ['assumption,amount,unit',...fields.map(k=>[k,p[k],units[k]].join(',')),
            'order,'+order+',W=wet D=dry','','Annual water balance in root-equivalent m³ except rain in mm',
            columns.join(','),...result.rows.map(r=>columns.map(c=>round(r[c])).join(','))].join('\r\n')+'\r\n';
  }
  const api={base,examples,units,fields,simulate,orders,all,maxArea,csv};
  if(typeof module!=='undefined'&&module.exports) module.exports=api;
  else host.SaharaWater=api;
})(typeof window==='undefined'?globalThis:window);
