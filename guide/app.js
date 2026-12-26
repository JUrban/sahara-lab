'use strict';
const by=id=>document.getElementById(id);
const fmt=(n,d=2)=>n!==0 && Math.abs(n)<Math.pow(10,-d)?Number(n.toPrecision(3)).toString():n.toLocaleString('en-US',{maximumFractionDigits:d});
function money(n){for(const [v,u] of [[1e12,'tn'],[1e9,'bn'],[1e6,'m']]) if(n>=v)return '$'+fmt(n/v,3)+u;return '$'+fmt(n,n>100?0:2)}
const vol=n=>n>=1e8?fmt(n/1e9,4)+' km³':n>=1e6?fmt(n/1e6,3)+' million m³':fmt(n,1)+' m³';
const power=n=>n>=1e9?fmt(n/1e9,3)+' TWh':n>=1e6?fmt(n/1e6,3)+' GWh':n>=1e3?fmt(n/1e3,2)+' MWh':fmt(n,2)+' kWh';
const ha=n=>fmt(n,3)+' ha';
const cases=[
{
 name:'Desalination', title:'How big is the water system?',page:24,
 inputs:[['Area in km²',90000,0,9e6],['Net gap in mm/yr',300,0,5000],['Water efficiency %',80,1,100],['Pump head in m',300,0,5000],['Plant kWh/m³',3.5,0,100],['Pump efficiency %',80,1,100],['Water price $/m³',1,0,100],['Power price $/kWh',.06,0,10],['RO recovery %',45,1,90],['Plant uptime %',90,1,100]],
 presets:{'Coastal parcel':[100,300,85,50,3.5,80,1,.06,45,90],'1% favourable':[9e4,100,90,50,2.5,80,.5,.06,45,90],'1% sparse cover':[9e4,300,80,300,3.5,80,1,.06,45,90],'1% woodland':[9e4,1200,80,300,3.5,80,1,.06,45,90],'1% demanding':[9e4,600,70,800,6,80,1.9,.06,45,90],'All Sahara · sparse':[9e6,300,80,300,3.5,80,1,.06,45,90]},
 calc([a,d,e,h,ro,pe,p,ep,r,u]){
  const n=a*d*1000,v=n*100/e, pump=9.81*h/(3600*pe/100), bill=v*(p+pump*ep), energy=v*(pump+ro);
  return [[['Sahara share',fmt(a/90000,4)+'%'],['Net annual gap',vol(n)],['Fresh product / year',vol(v)],['Brine / year',vol(v*(100/r-1))],['Plants at 100,000 m³/day',fmt(Math.ceil(v/(365000*u)))],['Pump energy per m³',fmt(pump,3)+' kWh'],['Electricity / year',power(energy)],['Annual water bill',money(bill)],['Water bill per ha',a?money(bill/(a*100)):'No area'],['Gross m³/ha/year',fmt(1000*d/e,1)]], 'Plant count rounds up to whole units. Energy includes desalination and pumping. Price already includes production energy. Excludes distribution capital, ecological mitigation and maintenance outside the plant.']
 },
 how:'At 80% efficiency, 300 mm net represents sparse cover at 3,750 m³/ha gross. The woodland comparison uses 1,200 mm net or 15,000 m³/ha gross. Multiply km² by 1,000 and net depth in mm, then divide by the efficiency fraction. RO means reverse osmosis.'
},
{
 name:'Town woodland',title:'Can the trees survive the hottest months?',page:21,
 inputs:[['Annual available m³',3285000,0,1e10],['Annual m³ per ha',15000,1,1e6],['Summer m³/day',6000,0,1e8],['Summer m³/ha/day',80,0.01,1000],['Hot days',90,1,364],['Proposed hectares',25,0,1e6],['Usable storage m³',0,0,1e10],['Treatment $/m³',.4,0,25]],
 presets:{'5 ha pilot':[3285000,15000,6000,80,90,5,0,.4],'25 ha core':[3285000,15000,6000,80,90,25,0,.4],'60 ha comparison':[3285000,15000,6000,80,90,60,0,.4],'25% summer cut':[3150000,15000,4500,80,90,60,0,.4],'Annual limit':[3285000,15000,6000,80,90,219,0,.4],'With storage':[3285000,15000,6000,80,90,219,1036800,.4]},
 calc([y,t,s,d,n,a,st,price]){
  if(y<s*n || t<d*n)throw Error('The hot season alone exceeds the annual supply or demand you entered. Make the annual totals consistent with those daily values.');
  if(t>365*d)throw Error('This would imply higher daily demand in the cool season. Check gross annual demand and summer use.');
  const otherY=y-s*n,otherT=t-d*n,otherLimit=otherT>0?(otherY+st)/otherT:Infinity,peak=(s*n+st)/(d*n),limit=Math.min(y/t,peak,otherLimit),gap=Math.max(0,(a*d-s)*n,a*otherT-otherY);
  return [[['Annual area ceiling',ha(y/t)],['Summer, no storage',ha(s/d)],['Two-season ceiling',ha(limit)],['Plan water / year',vol(a*t)],['Summer need / day',vol(a*d)],['Seasonal storage needed',a*t>y?'Annual deficit':vol(gap)],['Treatment / year',money(a*t*price)],['Plan exceeds limit by',ha(Math.max(0,a-limit))]], a>limit+1e-8?'The proposal falls short of water. Reduce the planted area or improve secure supply. Storage alone cannot fix an annual deficit.':'The proposal fits these two assumed seasons. Verify drought reserve, outages, storage losses, water quality and drainage before planting.']
 },
 how:'Annual totals include the hot season. Supply and demand are uniform within each of two seasons. The ceiling is the smallest of the annual limit and both seasonal limits after storage. Storage is lossless, available when needed and refillable from the other season. Use the 72 town scenarios to check drought and reserve needs before treating this as a firm limit.'
},
{
 name:'Runoff',title:'How much land can catchment water support?',page:19,
 inputs:[['Donor area in ha',1000,0,1e8],['Rain in mm',100,0,4000],['Runoff %',20,0,100],['Diverted % of runoff',50,0,100],['Root delivery %',75,0,100],['Extra mm required',150,.01,5000]],
 presets:{'Dry season':[1000,50,8,50,75,150],'No storms':[1000,0,0,50,75,150],'Wadi pulse':[4000,20,15,30,60,100]},
 calc([a,p,r,f,e,d]){
  const rain=a*p*10,run=rain*r/100,cap=run*f/100,net=cap*e/100,area=net/(d*10);
  return [[['Rain on donor',vol(rain)],['Total runoff',vol(run)],['Undiverted runoff',vol(run-cap)],['At the roots',vol(net)],['Receiving area',ha(area)],['Donor per receiving ha',area?fmt(a/area,2)+' ha':'No supply']],f>50?'More than half of runoff would be diverted. This is a calculation only. Check downstream water, safety, habitat and recharge before any diversion.':'The donor area is separate. Verify available water and year-round demand locally. Direct rain on receiving land is excluded.']
 },how:'Gross rain equals ha × mm × 10. Apply runoff, permitted diversion and delivery fractions in order. Divide the resulting cubic metres by ten times the extra depth in mm. Use the same time interval for both.'
},
{
 name:'Fog',title:'How many seedlings could the fog water serve?',page:23,
 inputs:[['Mesh area in m²',1000,0,1e8],['L/m²/day averaged',1.6,0,100],['Usable share %',80,0,100],['L per starting plant',100,1,1e5],['Survival %',60,0,100],['Field m³/ha/year',5000,1,1e6]],
 presets:{'2020 rate':[1000,1.6,80,100,60,5000],'2021 rate':[1000,6,80,100,60,5000],'2022 rate':[1000,3.9,80,100,60,5000]},
 calc([a,d,e,l,s,t]){
  const v=a*d*365/1000*e/100,b=Math.floor(v*1000/l+1e-7);
  return [[['Usable volume / year',vol(v)],['Average daily supply',vol(v/365)],['Seedlings started',fmt(b)],['Illustrative survivors',fmt(Math.floor(b*s/100))],['Alternative irrigated area',ha(v/t)],['Relative to 2020 rate',fmt(d/1.6,2)+'×']],'Seedling and field uses are mutually exclusive. Survival is a scenario input. Local climate and water after planting determine persistence.']
 },how:'Three observed Sidi Ifni rates illustrate the risk. The lower 2021–22 rate would oversize demand by 2.44× against 2020. Test for at least five years including poor conditions and check longer local records. The proposed period is a design choice.'
},
{
 name:'Farm budget',title:'How much does durable restoration cost?',page:18,
 inputs:[['Regrowth ha',300,0,1e8],['Five-year regrowth $/ha',100,0,1e6],['Crop half-moons ha',400,0,1e8],['Zaï pits ha',300,0,1e8],['Stone lines ha',200,0,1e8],['Pasture basins ha',100,0,1e8],['Earthwork cost factor',1,.01,1000],['Earthwork upkeep %',12,0,100],['Years of upkeep',4,0,200],['Shared costs in $',250572,0,1e12],['Area qualifying %',60,0,100]],
 presets:{'90% qualify':[300,100,400,300,200,100,1,12,4,250572,90],'30% qualify':[300,100,400,300,200,100,1,12,4,250572,30],'Earthworks +40%':[300,100,400,300,200,100,1.4,12,4,250572,60],'Regrowth $200/ha':[300,200,400,300,200,100,1,12,4,250572,60]},
 calc([g,gc,a,b,c,d,m,r,y,x,q]){
  const area=g+a+b+c+d,trees=g*gc,works=(a*448+b*418+c*581+d*653)*m,up=works*r/100*y,all=trees+works+up+x,good=area*q/100;
  return [[['Treated land',ha(area)],['Regrowth, five years',money(trees)],['Earthwork setup',money(works)],['Earthwork upkeep',money(up)],['Shared costs',money(x)],['Full package',money(all)],['Qualifying land',ha(good)],['Cost per qualifying ha',good?money(all/good):'None qualify']], 'Assume distinct land for each treatment. The qualifying share is illustrative. Compare each method with local controls. Land purchases are excluded.']
 },how:'Regrowth uses $20/ha in reported protection labour plus an assumed $80/ha for other field work over five years. The setup rates of $448, $418, $581 and $653/ha come from the Niger assessment. Apply the multiplier and annual upkeep only to earthworks. Some packages include guarding and replacement. Check overlap and price recurring pit work separately. See research chapter 51. Enter shared costs once.'
},
{
 name:'Salt',title:'How fast does salt enter the root zone?',page:20,
 inputs:[['Area in ha',1,0,1e8],['Irrigation m³/ha/yr',8000,0,1e6],['Salt in water, g/L',1,0,200],['Drain flow m³/ha/yr',0,0,1e6],['Drain salinity, g/L',5,0,300],['Harvest export kg/ha',0,0,1e6]],
 presets:{'No drainage':[1,8000,1,0,5,0],'Export via drainage':[1,8000,1,1600,5,0]},
 calc([a,v,s,d,q,k]){
  const incoming=v*s,net=incoming-d*q-k;
  return [[['Input per ha',fmt(incoming/1000,3)+' t'],['Drain export per ha',fmt(d*q/1000,3)+' t'],['Net change per ha',fmt(net/1000,3)+' t'],['Net change all land',fmt(net*a/1000,3)+' t'],['Annual drain flow',vol(a*d)]],net<0?'A negative result would require removal of earlier deposits or another salt input. Check measured stores, capillary rise and drainage.':'Salt in drainage still requires an acceptable outlet. This arithmetic cannot prescribe a safe leaching fraction or predict crop damage.']
 },how:'One gram per litre equals one kilogram per cubic metre. Subtract measured exports in drainage and harvest from irrigation imports. Other exchanges such as groundwater, fertiliser and dust are omitted.'
},
{
 name:'Inland sea',title:'What does a salt lake give back?',page:26,
 inputs:[['Lake area in km²',1000,0,9e6],['Net evaporation m/yr',2,0,10],['Feed salt kg/m³',35,0,100],['Head in m',100,0,1000],['Turbine efficiency %',85,0,100],['Added local rain %',10,0,100],['Rain footprint km²',10000,1,1e8],['Plant kWh/m³',3.5,0.1,100]],
 presets:{'No rain credit':[1000,2,35,100,85,0,1e4,3.5],'Tenfold lake area':[10000,2,35,100,85,10,1e4,3.5]},
 calc([a,e,s,h,ef,r,f,p]){
  const v=a*1e6*e,en=v*9.81*h/3600*ef/100;
  return [[['Annual seawater feed',vol(v)],['Salt added per year',fmt(v*s/1e9,3)+' Mt'],['Turbine output / year',power(en)],['Fresh product equivalent',vol(en/p)],['Assumed added rain',fmt(v*r/100/f/1000,2)+' mm']], 'The rainfall fraction is a thought experiment. The firm planning value is zero. Mt means million tonnes. Seepage, salinity feedback, initial filling, friction and delivery losses are omitted.']
 },how:'Maintain a constant lake level by replacing net evaporation. Salt accumulates without an outlet. Turbine electricity equals annual volume × 9.81 × head × efficiency ÷ 3,600. Convert its upper-bound freshwater equivalent using plant energy only.'
},
{
 name:'243 water scenarios',title:'Which designs stay inside both annual limits?',page:34,
 inputs:[['Area in km²',90000,0.01,9000000],['Water budget $bn/yr',10,0,10000],['Energy limit TWh/yr',100,0,100000],['Power price $/kWh',.06,0,10],['Pump efficiency %',80,1,100]],
 presets:{'Central limits':[90000,10,100,.06,80],'Larger budget':[90000,25,100,.06,80],'Larger grid too':[90000,40,200,.06,80],'One tenth the area':[9000,10,100,.06,80]},
 calc([a,b,en,p,eff]){
  const fits=[0,0,0];let okB=0,okE=0;
  [100,300,600].forEach((d,i)=>{
   for(const e of [.7,.8,.9])for(const h of [50,300,800])for(const k of [2.5,3.5,6])for(const pr of [.5,1,1.9]){
    const v=a*d/1e6/e,pump=9.81*h/36/eff,elec=v*(k+pump),cost=v*(pr+p*pump);
    if(cost<=b)okB++;
    if(elec<=en)okE++;
    if(cost<=b && elec<=en)fits[i]++
   }
  });
  const total=fits.reduce((a,b)=>a+b,0);
  return [[['Within budget',okB+' / 243'],['Within energy limit',okE+' / 243'],['Both at 100 mm',fits[0]+' / 81'],['Both at 300 mm',fits[1]+' / 81'],['Both at 600 mm',fits[2]+' / 81'],['Within both limits',total+' / 243']], 'These are counts of combinations. They do not measure the probability of success. Full project costs will exceed this water-only budget.']
 },how:'Each depth is tested with 70%, 80% and 90% water efficiency, 50, 300 and 800 m of head, 2.5, 3.5 and 6 kWh/m³ plant electricity, and plant prices of $0.50, $1 and $1.90 per m³. The woodland gap of 1,200 mm lies outside these 243 combinations. Select 1% woodland in Desalination for that case.'
},
{
 name:'72 town scenarios',title:'How much woodland can the town promise?',page:35,
 inputs:[['Intended area in ha',25,0,100000],['Summer flow change %',0,-100,100],['Demand change %',0,-95,500],['Reserve held back %',10,0,100]],
 presets:{'45 ha · no reserve':[45,0,0,0],'60 ha · no reserve':[60,0,0,0],'With 10% reserve':[45,0,0,10],'Hotter drought':[25,-20,20,10],'5 ha pilot':[5,-20,20,10]},
 calc([a,flow,dem,f]){
  const limits=[];
  for(const aq of [2400000,3285000,3650000])for(const q of [4500,6000,7500])for(const ay of [12000,15000,28571])for(const sy of [60,80,100]){
   if(ay>sy*365) continue;
   const summer=q*(1+flow/100)/sy,cool=(aq-q*90)/(ay-sy*90);
   limits.push(Math.min(summer,cool)*(1-f/100)/(1+dem/100))
  }
  limits.sort((x,y)=>x-y);
  const n=limits.length,med=(limits[n/2-1]+limits[n/2])/2;
  const left=4500*(1+flow/100)*(1-f/100)-100*(1+dem/100)*a;
  return [[['Cases meeting demand',limits.filter(v=>v+1e-8>=a).length+' / '+n],['Smallest ceiling',ha(limits[0])],['Middle ceiling',ha(med)],['Largest ceiling',ha(limits[n-1])],['Excess in worst case',ha(Math.max(0,a-limits[0]))],['Worst summer balance/day',vol(left)],['3-day peak backup',vol(a*100*(1+dem/100)*3)]], 'Supply changes affect the 90 summer days only. Reserve and demand changes apply in both seasons. Negative balance means a deficit. The backup volume covers three peak days before storage losses.']
 },how:'Nine of the initial 81 cases imply higher daily demand during the 275 cooler days. The remaining 72 compare both seasons without storage. The binding summer supports 45 ha without reserve, 40.5 ha with 10% held back, or 27 ha in the hotter drought with that reserve.'
},
{
 name:'Solar power',title:'How much land could a fixed solar fleet serve?',page:37,
 inputs:[['Solar capacity GW',1,0,5000],['Capacity factor %',25,0,100],['Power available %',100,0,100],['Pump head in m',300,0,5000],['Plant kWh/m³',3.5,.1,100],['Pump efficiency %',80,1,100],['Gross m³/ha/yr',3750,1,1e6],['RO recovery %',45,1,90]],
 presets:{'Coast':[1,25,100,50,3.5,80,3750,45],'Inland plateau':[1,25,100,800,3.5,80,3750,45],'Intensive shade':[1,25,100,300,3.5,80,15000,45],'Allow 20% losses':[1,25,80,300,3.5,80,3750,45]},
 calc([cap,cf,av,h,ro,eff,g,r]){
  const el=cap*8760*1e6*cf/100*av/100,prod=el/(ro+9.81*h/36/eff),ar=prod/g;
  return [[['Usable energy / year',power(el)],['Product / year',vol(prod)],['Brine / year',vol(prod*(100/r-1))],['Irrigable area',fmt(ar/100,2)+' km²'],['Equivalent hectares',ha(ar)],['Sahara share',fmt(ar/9e6,5)+'%']], 'This is an annual energy ceiling. Check peak demand, freshwater storage, curtailment, land rights and environmental approvals independently.']
 },how:'Annual electricity equals installed GW × 8.76 TWh per GW × capacity factor × available share. Divide the energy in kWh by the electricity per m³ including pumping, then divide product by gross water use per hectare. Water losses are already included in the gross use input.'
},
{
 name:'Oasis network',title:'How many of the planned hectares get enough runoff?',page:42,
 inputs:[['Number of sites',100000,1,1e7],['Hillside ha per site',100,0,1e6],['Garden ha per site',4,.01,1e6],['Seasonal rain in mm',100,0,4000],['Rain running off %',20,0,100],['Runoff diverted %',50,0,100],['Reaching roots %',75,0,100],['Extra mm required',150,.01,5000],['Setup $ per site',25000,0,1e9],['Shared costs in $',0,0,1e12]],
 presets:{
 '100,000 gardens':[100000,100,4,100,20,50,75,150,25000,0],
 'Low runoff':[100000,100,4,100,8,50,75,150,25000,0],
 'Dry year':[100000,100,4,50,8,50,75,150,25000,0],
 'Rainless':[100000,100,4,0,0,50,75,150,25000,0],
 '$100k per site':[100000,100,4,100,20,50,75,150,100000,0],
 '12-site pilot':[12,100,4,100,20,50,75,150,25000,300000],
 'Dry pilot':[12,100,4,50,8,50,75,150,25000,300000]
 },
 calc([sites,donor,area,p,r,f,e,d,setup,shared]){
  if(!Number.isInteger(sites))throw Error('Enter a whole number of sites.');
  const net=donor*p*10*(r/100)*(f/100)*(e/100),need=10*d*area;
  const served=net>=need?area:net/(10*d),short=Math.max(0,need-net),bill=sites*setup+shared;
  const region=x=>x>=100?fmt(x/100,4)+' km²':ha(x);
  const cubic=x=>x>=1e6?fmt(x/1e6,3)+' million m³':vol(x);
  return [[['Contributing hillsides',region(donor*sites)],['Planned gardens',region(area*sites)],['At roots per site',vol(net)],['Potential depth if spread evenly',fmt(net/(10*area),2)+' mm'],['Full supplement per site',ha(served)],['Total at full supplement',region(served*sites)],['Gap per site',vol(short)],['Total shortfall',cubic(short*sites)],['Setup only',money(sites*setup)],['Setup plus shared costs',money(bill)]],
   (short>0?'Only '+fmt(100*served/area,2)+'% of the planned area can receive the full supplement. ':'The seasonal volume can cover the planned area. ')+
   'This is a water ceiling. It assumes separate catchments and equal conditions at every site. Check rights, storm timing and downstream flow. '+(shared===0?'The setup estimate omits surveys, land agreements, maintenance and emergency water.':'Shared costs apply once across the network. The pilot allows $300,000 beyond setup and excludes land purchases and external water.')]
 },how:'Hillside hectares × seasonal mm × 10 × runoff, diversion and delivery fractions gives m³ available to roots per site. Divide by 10 times the target supplement in mm and cap at the garden area. Direct rain on gardens is separate. All costs are illustrative. See pages 42–43.'
},
{
 name:'Water reuse',title:'How far could an allocated share of a pipeline reach?',page:41,
 inputs:[['Annual flow, million m³',140,0,1e5],['Allocated to project %',10,0,100],['Delivered to district %',90,0,100],['Gross m³/ha/year',15000,1,1e6]],
 presets:{'10% with losses':[140,10,90,15000],'No surplus':[140,0,90,15000],'Full flow · sparse':[140,100,100,3750],'Full flow · intermediate':[140,100,100,7500],'Full flow · woodland':[140,100,100,15000],'10% · sparse':[140,10,100,3750],'10% · intermediate':[140,10,100,7500],'10% · woodland':[140,10,100,15000]},
 calc([million,share,delivered,rate]){
  const supply=million*1e6,assigned=supply*(share/100),usable=assigned*(delivered/100),area=usable/rate;
  const annual=x=>x>=1e6?fmt(x/1e6,3)+' million m³':vol(x);
  return [[['Outside this allocation',annual(supply-assigned)],['Allocated annually',annual(assigned)],['Conveyance losses',annual(assigned-usable)],['Reaches the district',annual(usable)],['Annual area ceiling',ha(area)],['Equivalent area',fmt(area/100,3)+' km²']],
   'This compares hypothetical allocations. Shafdan water already serves farms. Only independently verified surplus should enter a new budget. Annual volume cannot establish dry-season reliability. Use Town woodland for peak flows.']
 },how:'Multiply the pipeline flow by the project share and the fraction delivered to the district. Divide by gross annual water per hectare, which includes losses inside the district. Full flow presets are scale comparisons only.'
}

];
const aliasMap=new Map();
for(const set of [
 ['desalination','desalinate','desalinated','desalting','desalinisation','desalinization','desal','ro','swro','osmosis'],
 ['fog','fogs','foggy'],['tree','trees'],['root','roots'],['halfmoon','halfmoons','demilune','demilunes'],
 ['fmnr','regrowth','regeneration','regrow','resprout','resprouting'],
 ['solar','photovoltaics','photovoltaic','pv'],['oasis','oases'],['grove','groves'],
 ['israel','israeli'],['tunisia','tunisian'],['jesr','jessour'],['liman','limans'],['catchment','catchments'],['garden','gardens'],['runoff','runoffs'],
 ['robot','robots','robotic'],['salty','salinity','saline','salt','salts'],
 ['wastewater','effluent','sewage'],['forest','forests','woodland','woodlands'],
 ['aquifer','aquifers'],['cloud','clouds'],['rain','rainfall','rainwater'],['dune','dunes'],
 ['seedling','seedlings'],['farm','farms','farmland'],['dam','dams'],['wind','winds'],
 ['wells','well'],['wadis','wadi'],['greenhouses','greenhouse'],['irrigated','irrigation','irrigate','irrigating'],
 ['cost','costs'],['drains','drain','drainage'],['grazing','graze'],['foggaras','foggara']
])for(const t of set)aliasMap.set(t,set[0]);
function tokens(s){
 return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/\breverse[\s-]+osmosis\b/g,'desalination').replace(/\bhalf[\s-]+moons?\b/g,'halfmoon').replace(/\bdemi[\s-]+lunes?\b/g,'halfmoon').replace(/\bwaste[\s-]+water\b/g,'wastewater').replace(/\bfarm(er)?[\s-]+managed[\s-]+natural[\s-]+regeneration\b/g,'fmnr').split(/[^a-z0-9]+/).filter(Boolean).map(t=>aliasMap.get(t)||t)
}
function init(){
 const cards=[...document.querySelectorAll('.idea')],chapters=[...document.querySelectorAll('.cat')],filters=['q','theme','cost','stage'].map(by);
 const searchIndex=cards.map(el=>new Set(tokens(el.dataset.query)));
 function filter(){
  let count=0;const [q,t,c,s]=filters.map(e=>e.value.trim());
  const wanted=tokens(q);
  cards.forEach((el,i)=>{el.hidden=!!((t && el.dataset.group!==t)||(s && el.dataset.stage!==s)||(c && el.dataset.cost!==c)||!wanted.every(term=>searchIndex[i].has(term)));count+=!el.hidden;});
  chapters.forEach(el=>el.hidden=!el.querySelector('.idea:not([hidden])'));
  by('found').textContent=count?count+' of 72 proposals':'No matches. Broaden the filters.';
 }
 filters.forEach(el=>el.addEventListener('input',filter));
 function clear(){filters.forEach(e=>e.value='');filter()}
 by('resetF').onclick=clear;
 document.addEventListener('click',ev=>{const a=ev.target.closest('a');if(a && a.dataset.calc!==undefined){choose(Number(a.dataset.calc));return}if(a && /^#p([6-9]|1[0-7])$/.test(a.getAttribute('href')))clear()});
 let active=0,fields=[],sheet=[];
 const saved=new Map();
 function run(){
  const m=cases[active],box=by('results');box.replaceChildren();
  const exportButton=by('exportLab');exportButton.disabled=true;sheet=[];
  try{
   const values=fields.map((it,j)=>{if((active===10 && j===0 ||active===1 && j===4 ||active===4 && j===8) && it.value!=='' && !Number.isInteger(it.valueAsNumber))throw Error(active===10?'Enter a whole number of sites.':'Enter a whole number for '+m.inputs[j][0]+'.');if(it.value===''||!Number.isFinite(it.valueAsNumber)||!it.validity.valid)throw Error('Check “'+m.inputs[j][0]+'”. Enter a number between '+it.min+' and '+it.max+'.');return it.valueAsNumber});
   const [rows,comment]=m.calc(values);
   sheet=[['Calculator',m.name],['Group','Item','Value'],
          ...m.inputs.map(([key],i)=>['Input',key,values[i]]),
          ...rows.map(([key,v])=>['Output',key,v]),['Notes','Interpretation',comment],['Notes','Method',m.how]];
   exportButton.disabled=false;
   for(const [label,value] of rows){
    const row=document.createElement('div'),l=document.createElement('small'),v=document.createElement('b');
    l.textContent=label;v.textContent=value;row.append(l,v);box.append(row)
   }
   const p=document.createElement('p');p.textContent=comment;box.append(p)
  }catch(err){box.textContent=err.message}
 }
 function choose(j,preset){
  if(fields.length)saved.set(active,fields.map(input=>input.value));
  active=j;const m=cases[j];
  if(preset===undefined)preset=saved.get(j);
  [...by('tabs').children].forEach((el,k)=>el.setAttribute('aria-pressed',j===k?'true':'false'));
  by('fields').replaceChildren();by('labTitle').textContent=m.title;
  fields=m.inputs.map(([name,def,min,max],i)=>{
    const l=document.createElement('label'),ip=document.createElement('input');l.textContent=name;ip.type='number';ip.required=true;ip.step=(j===10&&i===0||j===1&&i===4||j===4&&i===8)?'1':'any';ip.min=min;ip.max=max;ip.value=preset?preset[i]:def;ip.oninput=run;l.append(ip);by('fields').append(l);return ip
  });
  const a=by('presets');a.replaceChildren();
  for(const [name,vals] of Object.entries(m.presets)){const b=document.createElement('button');b.textContent=name;b.onclick=()=>choose(j,vals);a.append(b)}
  by('how').textContent=m.how+' ';const link=document.createElement('a');link.textContent='Read the worked example.';link.style.textDecoration='underline';link.href='#p'+m.page;by('how').append(link);run()
 }
 cases.forEach((v,j)=>{const a=document.createElement('button');a.textContent=v.name;a.onclick=()=>choose(j);by('tabs').append(a)});
 by('resetL').onclick=()=>choose(active,null);
 by('exportLab').onclick=()=>{
  if(!sheet.length)return;
  const file=new Blob(['\uFEFF'+toCsv(sheet)],{type:'text/csv;charset=utf-8'});
  const el=document.createElement('a'),url=URL.createObjectURL(file);
  el.href=url;el.download='sahara-'+codes[active]+'.csv';el.click();
  setTimeout(()=>URL.revokeObjectURL(url),4000);
 };
 const codes=['desalination','town','runoff','fog','budget','salt','inland-sea','water-scenarios','town-scenarios','power','gardens','reuse'];
 const request=typeof location!=='undefined'?new URLSearchParams(location.search).get('calc'):null;
 choose(Math.max(0,codes.indexOf(request)));filter()
}
function toCsv(rows){
 return rows.map(row=>row.map(val=>'"'+String(val).replaceAll('"','""')+'"').join(',')).join('\r\n')+'\r\n';
}
if(typeof document!=='undefined')init();
if(typeof module!=='undefined')module.exports={cases,fmt,toCsv};

