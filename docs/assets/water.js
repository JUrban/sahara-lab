'use strict';
function waterBounds(data,area,share,grade,delivery,rate,peak,flow){
  // Annual threshold = numerator / denominator. All values in this grid
  // are exactly representable integers after the half-hectare scaling.
  const numerator=2*area*rate*peak*10000, denominator=2*share*delivery*flow;
  let lower=0,upper=0,equal=0;
  for(const [,,g,units,n] of data){
    if(!grade.includes(g))continue;
    const available=units*100000*denominator;
    if(available>=n*numerator){lower++;equal+=n;}
    upper+=Math.min(n,Math.floor(available/numerator));
  }
  return {lower,upper,equal,threshold:numerator/denominator};
}
if(typeof module!=='undefined')module.exports=waterBounds;
if(typeof document!=='undefined'){
  const by=id=>document.getElementById(id);
  const dataset=JSON.parse(by('cells').textContent);
  const form=by('flow');
  function run(){
    const values=Array.from(form.querySelectorAll('select'),(el,i)=>i===2?el.value:Number(el.value));
    const {lower,upper,threshold,equal}=waterBounds(dataset,...values);
    by('countRange').textContent=lower+'–'+upper+' of 518 stations';
    by('threshold').textContent='Source threshold of '+threshold.toLocaleString('en-US',{maximumFractionDigits:2})+' m³ per year, expressed as an annual equivalent.';
    by('equal').textContent='An equal split within each group gives '+equal+'. This is one possible distribution.';
  }
  form.addEventListener('change',run);
  form.addEventListener('reset',()=>setTimeout(run,0));run();
}
