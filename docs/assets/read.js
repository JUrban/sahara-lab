/* Search the local text by section. No analytics, dependencies, storage or fetch. */
(function(host){
  'use strict';
  function words(s){
    return s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase().match(/[\p{Letter}\p{Number}]+/gu)||[];
  }
  const synonyms=[
    ['fog','fogs','foggy'],['desalination','desalting','desalinated','desalinate','desal'],
    ['israel','israeli'],['tunisia','tunisian'],['morocco','moroccan'],['egypt','egyptian'],
    ['regrowth','regeneration','fmnr'],['drip','drippers','dripper'],
    ['halfmoon','demilune'],['khettara','khettaras','foggara','foggaras','qanat','qanats']
  ];
  const aliases=new Map();
  synonyms.forEach(group=>group.forEach(w=>aliases.set(w,group)));
  function expand(token){
    if(aliases.has(token))return aliases.get(token);
    if(token.length<=3)return [token];
    return token.endsWith('s') ? [token,token.slice(0,-1)] : [token,token+'s'];
  }
  function entry(id,section,title,text){
    return {id,section,title,name:new Set(words(title)),tokens:new Set(words(section+' '+title+' '+text))};
  }
  function match(index,query){
    const ts=words(query);
    if(!ts.length)return [];
    const key=/^\d{1,2}$/.test(query.trim())?query.trim().padStart(2,'0'):'';
    const groups=ts.map(expand);
    const results=[];
    for(const item of index){
      if(key && item.id==='idea-'+key){results.push({item,score:100});continue;}
      if(key && item.id==='study-'+key){results.push({item,score:99});continue;}
      if(!groups.every(g=>g.some(v=>item.tokens.has(v))))continue;
      let score=groups.filter(g=>g.some(v=>item.name.has(v))).length*4;
      if(item.id.startsWith('ref-'))score-=1;
      if(item.section.toLowerCase()===query.trim().toLowerCase())score+=20;
      results.push({item,score});
    }
    return results.sort((a,b)=>b.score-a.score).map(r=>r.item);
  }
  if(typeof module!=='undefined' && module.exports){module.exports={words,entry,match};return;}
  const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
  const index=[];
  for(const ch of $$('.chapter')){
    let title=ch.querySelector('h2').textContent, id=ch.id;
    let sections=[], label='Ch. '+id.slice(-2);
    function save(){index.push(entry(id,label,title,sections.join(' ')));}
    for(const e of ch.children){
      if(e.tagName==='H3'){
        save();id=e.id;title=e.querySelector('a').lastChild.textContent;
        label=id.startsWith('idea-')?'Idea '+id.slice(-2):id.startsWith('study-')?'Study '+id.slice(-2):'Ch. '+ch.id.slice(-2);
        sections=[];
      }else if(!e.matches('.sectionnav,.chfoot,.eyebrow,.actions,.pair')){
        sections.push(e.textContent);
      }
    }
    save();
  }
  for(const src of $$('.source')){
    index.push(entry(src.id,src.id.slice(4),src.querySelector('h3 a').textContent,src.textContent));
  }
  const input=$('#q'), hits=$('#hits'), found=$('#found'), toc=$('#toc');
  function search(){
    const query=input.value.trim();
    found.replaceChildren();
    toc.hidden=Boolean(query);
    if(!query){hits.textContent='';return;}
    const matches=match(index,query);
    hits.textContent=matches.length+' match'+(matches.length===1?'':'es')+' in chapters and records.';
    if(!matches.length)hits.textContent+=' Try a shorter term or an idea number.';
    for(const item of matches){
      const a=document.createElement('a'), badge=document.createElement('span');
      a.href='#'+item.id;badge.textContent=item.section;
      a.append(badge,document.createTextNode(item.title));found.append(a);
    }
  }
  input.addEventListener('input',search);
  input.addEventListener('keydown',e=>{
    if(e.key==='Escape'){input.value='';search();}
    if(e.key==='Enter'&&found.firstElementChild)found.firstElementChild.click();
  });
  $('#find').hidden=false;
  search();
  if('IntersectionObserver' in host) {
    const links=$$('#toc a');
    const observer=new IntersectionObserver(events=>{
      for(const event of events){
        if(!event.isIntersecting)continue;
        links.forEach(a=>a.removeAttribute('aria-current'));
        const a=links.find(a=>a.hash==='#'+event.target.id);
        if(a)a.setAttribute('aria-current','location');
      }
    },{rootMargin:'-8% 0px -80% 0px'});
    $$('#reading article').forEach(e=>observer.observe(e));
  }
})(typeof window==='undefined'?globalThis:window);
