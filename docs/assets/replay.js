/* Historical replay. Keep individual reporting gaps visible in the input files.
   All internal arithmetic is in multiples of 1/240,000 litre. */
(function(host) {
  "use strict";
  const unit=240000;
  const labels="Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
  const settings={area:100,percent:75,annual:12000,profile:"flat",order:"net",capacity:5000};
  function validate(p){
    for(const [id,low,high,label] of [
      ["area",1,5000,"collection area"],["percent",0,100,"percentage collected"],
      ["annual",1,1000000,"annual demand"],["capacity",0,10000000,"tank size"]
    ]) {
      if(!Number.isInteger(p[id])||p[id]<low||p[id]>high) throw new RangeError(
        "Enter a whole number for "+label+" between "+low+" and "+high+".");
    }
    if(!["flat","summer","winter"].includes(p.profile) || !["net","rain_first","demand_first"].includes(p.order))
      throw new RangeError("Choose a demand schedule and order.");
  }
  function inputs(rows,p){
    return rows.map(([year,m,p10])=>{
      const high=p.profile==="summer" ? m>=6&&m<=9 : m<=2||m>=11;
      const demand=p.annual*10000*(p.profile==="flat"?2:high?4:1);
      return [p10*p.area*p.percent*240,demand];
    });
  }
  // Minimum carry capacity on a repeated cycle. Each entry is an amount
  // received (+) or requested (-). Two passes include the year boundary.
  function size(plan,order){
    const history=[];
    for(const [q,d] of plan){
      if(order==="net")history.push(q-d);
      if(order==="rain_first")history.push(q,-d);
      if(order==="demand_first")history.push(-d,q);
    }
    if(history.reduce((n,x)=>n+x,0)<0)return null;
    let carry=0,highest=0;
    for(const delta of history.concat(history)){
      carry=Math.max(0,carry-delta);
      highest=Math.max(carry,highest);
    }
    return highest;
  }
  function run(plan,cap,order){
    if(cap===null)return null;
    const rows=[];
    let storage=0;
    for(const [q,d] of plan){
      const open=storage;
      const available=order==="demand_first"?open:order==="rain_first"?Math.min(cap,open+q):open+q;
      const service=Math.min(d,available);
      storage=order==="rain_first"?available-service:Math.min(cap,open+q-service);
      const spill=open+q-service-storage;
      if(storage<0||spill<0||spill>q||!Number.isSafeInteger(storage))throw Error("Storage mismatch");
      rows.push([open,q,d,service,d-service,spill,storage].map(n=>n/unit));
    }
    const after=rows.slice(120);
    const total=i=>after.reduce((s,r)=>s+r[i],0);
    return {litres:cap/unit,rows,opening:after[0][0],met:after.filter(r=>r[4]===0).length,
      gap:total(4),spill:total(5),closing:after.at(-1)[6]};
  }
  function solve(rows,p=settings){
    validate(p);
    const plan=inputs(rows,p);
    const calibration=plan.slice(0,120);
    const smooth=Array.from({length:12},(_,m)=>[
      calibration.filter((_,i)=>i%12===m).reduce((a,r)=>a+r[0],0)/10,calibration[m][1]
    ]);
    return {mean:run(plan,size(smooth,p.order),p.order),
      decade:run(plan,size(calibration,p.order),p.order),custom:run(plan,p.capacity*unit,p.order)};
  }
  function feasible(rows,limit){
    let trailing=0;
    for(const r of rows){
      const wet=r[3],dry=r[4]-wet;
      trailing=Math.max(0,trailing+dry-wet*limit);
      if(trailing>limit)return false;
    }
    return true;
  }
  function gap(rows){
    let a=-1,b=rows.reduce((s,r)=>s+r[4],0),tail=0,highest=0;
    while(b-a>1){
      const mid=Math.floor((a+b)/2);
      if(feasible(rows,mid))b=mid;else a=mid;
    }
    for(const r of rows){
      const wet=r[3],dry=r[4]-wet;
      highest=Math.max(highest,tail+dry);
      tail=wet?dry:tail+dry;
    }
    return [b,highest];
  }
  function csv(result,p,meta){
    const output=[["station","record","area_m2","collection_pct","annual_l","schedule","order","design","capacity_l",
      "year","month","period","start_l","in_l","target_l","used_l","gap_l","spill_l","end_l"]];
    for(const [label,run] of Object.entries(result)) {
      if(!run)continue;
      run.rows.forEach((row,i)=>output.push([meta.station,meta.record,p.area,p.percent,p.annual,p.profile,p.order,label,
        run.litres,2008+Math.floor(i/12),i%12+1,i<120?"fit":"check",...row]));
    }
    return output.map(r=>r.map(v=>'"'+String(v).replaceAll('"','""')+'"').join(",")).join("\r\n")+"\r\n";
  }

  function init(){
    const get=id=>document.getElementById(id);
    const source=JSON.parse(get("replayData").textContent);
    const dropdown=get("trialStation"),variant=get("trialVariant");
    const f=v=>v.toLocaleString("en-GB",{maximumFractionDigits:3});
    const field=k=>get("trial-"+k);
    const descriptions={mean:"Average year",decade:"Ten-year record",custom:"Your tank"};
    let output=null,params,meta;
    function heading(kind,element,txt) {
      const el=document.createElement(kind);
      el.textContent=txt;element.append(el);return el;
    }
    function makeTable(parent,names,rows){
      const table=document.createElement("table");
      const header=table.createTHead().insertRow();
      for(const label of names)heading("th",header,label).scope="col";
      const body=table.createTBody();
      for(const row of rows){
        const tr=body.insertRow();
        heading("th",tr,row[0]).scope="row";
        for(const value of row.slice(1))tr.insertCell().textContent=value;
      }
      parent.replaceChildren(table);
      return table;
    }
    function selectYear(y){
      if(!output)return;
      const selected=get('trialModel').value;
      const calc=output[selected];
      const start=(y-2008)*12;
      const body=calc.rows.slice(start,start+12);
      get("trialYear").value=String(y);
      for(const b of get("trialMatrix").querySelectorAll("button")){
        b.setAttribute("aria-pressed",String(b.dataset.year===String(y)));
      }
      get("trialTableTitle").textContent=y+" · "+descriptions[selected]+" · litres";
      makeTable(get("trialDetails"),["Month","Start","In","Due","Used","Unmet","Spill","End"],
        body.map((row,m)=>[labels[m],...row.map(f)]));
    }
    function matrix(){
      if(!output)return;
      const selected=get("trialModel").value;
      const block=get("trialMatrix");
      block.replaceChildren();
      const calc=output[selected];
      for(let y=2018;y<=2024;y++){
        const start=(y-2008)*12;
        const year=calc.rows.slice(start,start+12);
        const count=year.filter(row=>row[4]===0).length;
        const b=heading("button",block,"");
        b.dataset.year=y;
        b.type="button";
        heading("strong",b,""+y);
        const cells=heading("span",b,"");
        cells.setAttribute("aria-hidden","true");
        for(const row of year) {
          const cell=heading("i",cells,row[4]===0?"":"×");
          cell.className=row[4]===0?"met":"miss";
        }
        heading("small",b,count+" / 12");
        b.setAttribute("aria-label",y+", "+count+" months met. Show monthly ledger.");
        b.addEventListener("click",()=>selectYear(y));
      }
      selectYear(Number(get("trialYear").value));
    }
    function update(rebuild=false){
      try{
        const site=dropdown.value;
        if(rebuild) {
          variant.replaceChildren();
          const first=heading("option",variant,"National tables");
          first.value="";
          source.alternatives.forEach((r,i)=>{
            if(r.name!==site)return;
            heading("option",variant,r.key+" · "+r.year+" comparison").value=String(i);
          });
          variant.disabled=variant.children.length===1;
        }
        const alt=variant.value===""?null:source.alternatives[Number(variant.value)];
        const record=source.series[site].map(row=>row.slice());
        if(alt){
          alt.mm.forEach((v,i)=>record[(alt.year-2008)*12+alt.start-1+i][2]=Math.round(v*10));
        }
        const p={};
        for(const key of Object.keys(settings))p[key]=typeof settings[key]==="number"?field(key).valueAsNumber:field(key).value;
        const data=solve(record,p);
        output=data;params=p;meta={station:site,record:alt?alt.key+" "+alt.year:"E71-E74"};
        get("trialFault").hidden=true;
        get("trialResults").hidden=false;
        get("trialSource").textContent=alt?alt.note+" Only the listed amounts change.":source.notes[site];
        makeTable(get("trialTotals"),["Tank design","Capacity, L","January 2018, L","Months met","Unmet, L","Spill, L"],
          Object.entries(data).map(([key,r])=>r?[descriptions[key],f(r.litres),f(r.opening),r.met+" / 84",f(r.gap),f(r.spill)]:
          [descriptions[key],"Infeasible","—","—","—","—"]));
        const mode=get("trialModel");
        for(const o of mode.options)o.disabled=!data[o.value];
        if(!data[mode.value])mode.value="custom";
        get("trialCondition").hidden=data.mean!==null;
        matrix();
        const gapRows=[];
        for(let start=6;start<record.length;start+=12){
          const cells=[2008+Math.floor(start/12)];
          for(const span of [3,12]){
            if(start+span>record.length){cells.push("—");continue;}
            const window=record.slice(start,start+span);
            cells.push(gap(window).join(" to "));
          }
          gapRows.push(cells);
        }
        makeTable(get("trialGaps"),["July of","Jul–Sep, days","Jul–Jun, days"],gapRows);
        get("trialGapsTitle").textContent="Longest gap at "+site;
      }catch(error){
        output=null;
        get("trialResults").hidden=true;
        get("trialFault").textContent=error.message;get("trialFault").hidden=false;
      }
    }
    dropdown.addEventListener("change",()=>update(true));
    variant.addEventListener("change",()=>update());
    for(const k of Object.keys(settings))field(k).addEventListener("input",()=>update());
    get("trialModel").addEventListener("change",matrix);
    get("trialYear").addEventListener("change",()=>selectYear(Number(get("trialYear").value)));
    get("trialReset").addEventListener("click",()=>{
      dropdown.value="N'Guigmi";
      get("trialModel").value="decade";get("trialYear").value="2020";
      for(const [k,v] of Object.entries(settings))field(k).value=v;
      update(true);
    });
    get("trialExport").addEventListener("click",()=>{
      if(!output)return;
      const a=document.createElement("a");
      const blob=new Blob([csv(output,params,meta)],{type:"text/csv;charset=utf-8"});
      a.href=URL.createObjectURL(blob);
      a.download="sahara-lab-replay.csv";a.click();
      setTimeout(()=>URL.revokeObjectURL(a.href),1200);
    });
    get("trialApp").hidden=false;
    update(true);
  }

  const api={settings,solve,gap,csv};
  if(typeof module!=="undefined"&&module.exports)module.exports=api;
  else {host.SaharaReplay=api;init();}
})(globalThis);
