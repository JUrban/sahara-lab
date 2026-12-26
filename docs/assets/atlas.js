/* Monthly normal comparisons. All raw values here are integers in tenths. */
(function(host){
  'use strict';
  const months="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
  const sum=a=>a.reduce((x,y)=>x+y,0);
  const f=x=>x.toFixed(1);
  function prepare(s){
    const year=sum(s.p);
    const shares=s.p.map(v=>v/year);
    return {...s,year,shares,weighted:sum(s.t.map((x,i)=>x*shares[i]))/10,
            low:2*year-s.p.filter(x=>x>0).length,high:2*year+12};
  }
  function compare(first,second) {
    const a=prepare(first), b=prepare(second);
    const ratio=Math.max(a.year,b.year)/Math.min(a.year,b.year);
    const terms=months.map((m,i)=>100*Math.min(a.shares[i],b.shares[i]));
    const close=10*Math.max(a.year,b.year)<=11*Math.min(a.year,b.year);
    const quality=(10*a.high<=11*b.low && 10*b.high<=11*a.low) ? "within" :
                  (10*a.low>11*b.high || 10*b.low>11*a.high) ? "outside" : "ambiguous";
    const overlap=sum(terms);
    return {a,b,ratio,terms,overlap,quality,close};
  }
  function chart(pair,unit){
    const {a,b}=pair;
    const one=s=>unit==='depth'?s.p.map(i=>i/10):unit==='heat'?s.t.map(i=>i/10):s.shares.map(i=>i*100);
    const left=one(a),right=one(b),m=Math.max(...left,...right);
    const step=m<=2?.5:m<=12?2:m<=50?10:m<=100?20:50;
    const max=Math.ceil(m/step)*step;
    const block=(value,name)=>'<i style="height:'+value*100/max+'%" class="item-'+name+'"></i>';
    const cells=months.map((label,i)=>'<div class="month" title="'+label+' · A '+f(left[i])+' · B '+f(right[i])+'">'+
      block(left[i],'a')+block(right[i],'b')+'<span>'+label+'</span></div>');
    return '<div class="monthplot"><div class="rainscale"><span>'+max+'</span><span>'+max/2+'</span><span>0</span></div>'+cells.join('')+'</div>';
  }
  function monthly({a,b,terms}){
    return months.map((m,i)=>[m,f(a.p[i]/10),f(b.p[i]/10),f(a.t[i]/10),f(b.t[i]/10),
           f(a.shares[i]*100),f(b.shares[i]*100),terms[i].toFixed(2)]);
  }
  function csv(pair){
    const {a,b}=pair;
    const meta=[a.id,b.id,a.city,b.city,a.review||b.review,"Japan Meteorological Agency ClimatView 1991–2020 via Sahara Lab"];
    const quote=v=>'"'+String(v).replaceAll('"','""')+'"';
    const header=['month','precip_a_mm','precip_b_mm','temp_a_c','temp_b_c','share_a_percent','share_b_percent',
             'overlap_points','id_a','id_b','station_a','station_b','review','source'];
    return [header,...monthly(pair).map(row=>row.concat(meta))].map(r=>r.map(quote).join(',')).join('\r\n')+'\r\n';
  }
  function start(){
    const get=id=>document.getElementById(id);
    const all=JSON.parse(get("points").textContent);
    const lookup=new Map(all.map(s=>[s.id,s]));
    const first=get('station-a'), second=get('station-b'), unit=get("units");
    const here=new URLSearchParams(location.search);
    let current;
    const roof=host.SaharaRoof?.init();
    function choose(a,b){
      first.value=lookup.has(a)?a:"40190";
      second.value=lookup.has(b)?b:"61223";
      draw();
    }
    function draw(){
      current=compare(lookup.get(first.value),lookup.get(second.value));
      const {a,b,overlap,ratio,quality,close}=current;
      if(roof)roof(current);
      const badge=(name,s)=>'<span class="dot-'+name+'">'+name.toUpperCase()+'</span> '+s.city;
      const summary=(title,n,info)=>'<div><span>'+title+'</span><strong>'+n+'</strong><small>'+info+'</small></div>';
      get('pair-stats').innerHTML=summary(badge("a",a), f(a.year/10)+' mm','Annual sum')+
            summary(badge("b",b), f(b.year/10)+' mm','Annual sum')+
            summary('Monthly overlap',f(overlap)+'%','Same calendar months');
      const warning=get('warning');
      warning.textContent=[a.id===b.id?'Both selectors show the same station.':'',a.review||b.review,
        Math.min(a.year,b.year)<100?'Under 10 mm in one or both annual sums. Rounding can have a large effect on shares.':''].filter(Boolean).join(' ');
      warning.hidden=!warning.textContent;
      get('mapkey').innerHTML='<span>'+badge("a",a)+'</span><span>'+badge("b",b)+'</span>';
      get('rainchart').innerHTML=chart(current,unit.value);
      get('chartnote').textContent=unit.options[unit.selectedIndex].text+' · A on the left, B on the right. The scale adapts to the larger value.';
      get('analogy').textContent='The larger total is '+f((ratio-1)*100)+'% above the smaller. '+
        (a.id===b.id?'Comparing a station to itself gives 100% overlap.':
        'The pair '+(close?'meets':'falls outside')+' our 10% comparison rule. '+
        (quality==='ambiguous'?'This result could change from rounding alone.':'Rounding alone would leave that result unchanged.'));
      get('weighted').textContent='Mean monthly temperature weighted by precipitation is '+f(a.weighted)+'°C for A and '+f(b.weighted)+'°C for B. This describes the wetter months, without measuring heat during storms.';
      const labels=['Month','A mm','B mm','A °C','B °C','A %','B %','Overlap'];
      get("pairtable").innerHTML='<table><caption>A · '+a.city+' &nbsp; B · '+b.city+'</caption><thead><tr>'+
        labels.map(t=>'<th scope="col">'+t+'</th>').join('')+'</tr></thead><tbody>'+monthly(current).map(([m,...values])=>
         '<tr><th scope="row">'+m+'</th>'+values.map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table>';
      const marker=(s,key,colour,sign)=>'<g transform="translate('+s.xy.join(' ')+')"><circle r="9" fill="'+colour+'" stroke="#fff" stroke-width="2"/>'+
        '<path d="M0 0 l'+sign*23+' 27" stroke="'+colour+'" stroke-width="2"/><circle cx="'+sign*23+'" cy="27" r="18" fill="'+colour+'"/>'+
        '<text x="'+sign*23+'" y="34" fill="white" font-size="20" text-anchor="middle" font-weight="700">'+key+'</text></g>';
      get("highlights").innerHTML=marker(a,"A","#116355",-1)+marker(b,"B","#a3401d",1);
      get("locations").innerHTML=badge("a",a)+' · '+a.altitude+' m<br>'+badge("b",b)+' · '+b.altitude+' m';
      get("pairlink").href="atlas.html?a="+a.id+"&b="+b.id+"&view="+unit.value+"#compare";
    }
    for(const s of [first,second,unit])s.addEventListener("change",draw);
    for(const b of document.querySelectorAll("[data-points]"))b.addEventListener('click',()=>choose(...b.dataset.points.split(',')));
    get("rainfile").addEventListener("click",()=>{
      const link=document.createElement('a');
      link.download='sahara-'+current.a.id+'-'+current.b.id+'.csv';
      link.href=URL.createObjectURL(new Blob(['\ufeff',csv(current)],{type:'text/csv;charset=utf-8'}));
      link.click();
      setTimeout(()=>URL.revokeObjectURL(link.href),2000);
    });
    unit.value=['depth','heat','share'].includes(here.get('view'))?here.get('view'):'depth';
    choose(here.get('a'),here.get('b'));
    get('compare').hidden=false;
  }
  const api=Object.freeze({prepare,compare,chart,monthly,csv,start});
  if(typeof module!=='undefined' && module.exports)module.exports=api;
  else {host.SaharaAtlas=api; start();}
})(globalThis);
