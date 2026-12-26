'use strict';
function validRecord(r){
  return !!r&&r.format==='sahara-lab/1'&&typeof r.idea==='string'&&/^(0[1-9]|[1-6][0-9]|7[0-2])$/.test(r.idea)&&
   Array.isArray(r.answers)&&r.answers.length===12&&r.answers.every(v=>typeof v==='string'&&v.length<=4000);
}
if(typeof module!=='undefined')module.exports=validRecord;
if(typeof document!=='undefined'){
  const by=id=>document.getElementById(id),pick=by('which'),status=by('status');
  const answers=Array.from(by('sheet').querySelectorAll('textarea'));
  const paper=Array.from(by('sheet').querySelectorAll('.paper'));
  const records=Object.create(null);
  let current='01';
  const empty=()=>answers.map(()=>'');
  function get(){return {format:'sahara-lab/1',idea:current,answers:answers.map(n=>n.value)}}
  function show(idea){
    current=idea;pick.value=idea;by('proposal').href='ideas/'+idea+'.html';
    const values=records[idea]||empty();answers.forEach((n,i)=>n.value=values[i]);
    status.textContent='';
  }
  const key=new URLSearchParams(location.search).get('idea');
  show(Array.from(pick.options).some(o=>o.value===key)?key:'01');
  pick.addEventListener('change',()=>{records[current]=get().answers;show(pick.value)});
  function paperCopy(){paper.forEach((p,i)=>p.textContent=answers[i].value)}
  window.addEventListener('beforeprint',paperCopy);
  by('print').addEventListener('click',()=>{paperCopy();window.print()});
  by('save').addEventListener('click',()=>{
    const blob=new Blob([JSON.stringify(get(),null,2)],{type:'application/json'});
    const url=URL.createObjectURL(blob),a=document.createElement('a');
    a.href=url;a.download='sahara-notes-'+current+'.json';
    document.body.append(a);a.click();a.remove();
    setTimeout(()=>URL.revokeObjectURL(url),2000);
    status.textContent='Download requested for proposal '+current+'. Check your downloads before closing the page.';
  });
  by('restore').addEventListener('change',async ev=>{
    const f=ev.target.files[0]; if(!f)return;
    try{
      if(f.size>350000)throw Error();
      const entry=JSON.parse(await f.text());
      if(!validRecord(entry))throw Error();
      records[current]=get().answers;
      if(records[entry.idea]?.some(x=>x.length)&&!window.confirm('Replace the open notes for proposal '+entry.idea+'?'))return;
      records[entry.idea]=entry.answers;show(entry.idea);
      status.textContent='Opened notes for proposal '+current+'.';
    }catch{status.textContent='Could not read that file. Choose an unmodified JSON record saved by this notebook.'}
    finally{ev.target.value=''}
  });
}
