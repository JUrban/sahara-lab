from pathlib import Path
from base64 import b64encode
from html import escape as es
from fontTools.ttLib import TTFont
import json,io,os,re,collections
base=Path(__file__).resolve().parent
docs=base.parent/'docs'
assets=docs/'assets'
pdf=docs/'Sahara-Field-Guide.pdf'
html=docs/'explorer.html'
refs=json.loads((base/'refs.json').read_text(encoding='utf-8'))
pages=[]; groups=[]; ideas=[]
costs=['Under $50k','$50k to < $500k','$500k to < $10m','$10m to < $1bn','$1bn or more']
stage={'+':'Start','?':'Trial','~':'Model','-':'Reject'}
for l in (base/'ideas.txt').read_text(encoding='utf-8').splitlines():
 if not l.strip():continue
 if l.startswith('#'):
  title,where,s,sub=l[1:].split('|');groups.append(dict(title=title,where=where,s=s,sub=sub,ids=[]))
 else:
  code,t,d,c=l.split('|');n=len(ideas)+1
  ideas.append(dict(n=n,t=t,d=d,c=c,cost=code[0],stage=stage[code[1]]))
  groups[-1]['ids'].append(n)
assert len(groups)==12 and len(ideas)==72 and all(len(g['ids'])==6 for g in groups)
def cite(nums):
 return '<span class="cite">['+' · '.join(f'<a href="#r{int(n)}">{int(n):02d}</a>' for n in str(nums).split(','))+']</span>'
def table(rows,style='',strong=()):
 out='<div class="tablewrap"><table class="'+style+'">'
 for i,r in enumerate(rows):
  f='th' if i==0 else 'td'
  out+='<tr'+(' class="strong"' if i in strong else '')+'>'+''.join(f'<{f}>{x}</{f}>' for x in r.split('|'))+'</tr>'
 return out+'</table></div>'
def row(t,d):return f'<div class="row"><h3>{t}</h3><div>{d}</div></div>'
def info(t,d):return f'<h3>{t}</h3><p>{d}</p>'
def box(t,d,cls='box'):
 return f'<div class="{cls}"><span class="label">{t}</span>{d}</div>'
def p(t):return f'<p>{t}</p>'
def note(t):return f'<p class="note">{t}</p>'
def stat(lbl,num,sub):return f'<div><span class="label">{lbl}</span><div class="big">{num}</div><p class="sm">{sub}</p></div>'
def multi(*a,cl='block'):return f'<div class="{["","","two","three","four"][len(a)]} {cl}">'+''.join(f'<div>{x}</div>' for x in a)+'</div>'
def bl(t,d):return f'<div class="block">{info(t,d)}</div>'
def bars(b,scale):
 return ''.join(f'<div class="bar"><span>{lbl}</span><div class="track"><div class="fill" style="width:{n/scale*100:.5f}%;background:{col}"></div></div><b>{v}</b></div>' for lbl,n,v,col in b)
def pg(section,k,t,lede,body,style='',sources='',sn='Evidence and background'):
 n=len(pages)+1
 src=f'<div class="sources">{sn} &nbsp; {cite(sources)}</div>' if sources else ''
 pages.append(f"""<section class="page {style}" id="p{n}">
 <header class="head"><a href="#p2"><b>SAHARA</b> &nbsp; / &nbsp; FIELD GUIDE</a><span>{section}</span></header>
 <div class="pbody"><div class="intro"><div class="kicker">{k}</div><h2>{t}</h2><p class="lede">{lede}</p></div>{body}</div>
 {src}<footer class="foot"><a href="#p2">Return to contents</a><span>{'72 proposals &nbsp; / &nbsp; Cost key on p. 5' if style=='cat' else 'December 2026'}</span><b>{n:02d}</b></footer></section>""")
def index(vals):return ''.join(f'<a class="indexitem" href="#p{n}"><span>{t}</span><b>{n:02d}</b></a>' for n,t in vals)
def data(f):return b64encode(Path(f).read_bytes()).decode()
cover=data(assets/'sahara.jpg')
pages.append(f"""<section class="page cover" id="p1"><div class="topcover">
<div class="kicker">Sahara Lab &nbsp; / &nbsp; Fourth edition &nbsp; / &nbsp; December 2026</div>
<h1>A greener<br>Sahara?</h1>
<p class="subtitle">72 proposals for grassland, farms and woodland, with lessons from Israel and Tunisia and a water budget for 100,000 oases.</p></div>
<img alt="Concept illustration of a seasonal river valley with woodland, scattered homes, sand and crescent-shaped rain catchments." src="data:image/jpeg;base64,{cover}">
<div class="covfoot"><p>Concept illustration of rain collecting behind crescent-shaped banks on the southern fringe. Research and writing by ChatGPT.</p><a href="#p2"><b>Explore</b></a></div></section>""")
pg('Orientation','01   /   The recommendation','Start with scattered green places',
'Let rainfall support most of the area, concentrate floodwater in valleys and reserve reliable irrigation for places where shade has exceptional value.',
box('My first choice','<h3>Fund a dry-season survival test before a planting drive.</h3><p>On worn farms, let local people protect regrowth and compare it with half-moons that catch runoff. Beside a town, test a small woodland on safely treated surplus water. Keep the projects separate so a lush irrigated grove cannot disguise failure elsewhere.</p>','highlight')+
row('For the most land','Support trees on farms and mobile grazing on the wetter fringe. Farmer-managed regrowth influenced an estimated 7 million ha in Niger by 2017, largely on the Sahelian side. That area includes farmland between trees. '+cite('9,11,15'))+
row('For real shade inside the desert','Protect existing oases and flood-fed trees first. Add irrigated groves beside towns with reliable treatment. They remain a utility service with a recurring bill. '+cite('7,25,31,32'))+
row('For a big bet','Test twelve runoff-fed gardens before scaling up. Track water left downstream and assume no extra rain. '+cite('75,79,54,55'))+
'<div class="rule"><h3>Inside this guide</h3></div>'+
multi(index([(3,'What a green Sahara once meant'),(4,'Where to work'),(5,'Cost and decision key'),(6,'Regrowth, rain and floods'),(9,'Desert refuges and oases'),(11,'Town woodlands'),(12,'Air, coasts and infrastructure'),(15,'Inventions and moonshots'),(17,'Vegetation and rainfall'),(18,'The first $1 million'),(19,'Runoff, wadis and salt')]),index([(21,'A forest on a town’s water supply'),(22,'Coastal farming and fog'),(24,'The one-percent test'),(26,'Inland seas and monsoons'),(28,'Portfolio, trials and review'),(32,'Field evidence and stress tests'),(36,'$100 and 1 GW field cards'),(38,'Israel and Tunisia in the field'),(42,'Could 100,000 oases work?'),(43,'A twelve-site pilot'),(44,'85 linked references')]),cl='')+
note('The companion explorer includes filters and twelve calculators for water, cost and reliability. All budgets are illustrative US dollars unless stated otherwise.'))
pg('Orientation','02   /   The ecological baseline','The earlier Sahara was a mosaic',
'Around 6,000 years ago, during the African Humid Period, stronger summer sunlight associated with Earth’s orbit pushed monsoon rains farther north. Grasslands, lakes, wetlands and woody patches occupied places now much drier. A continuous rainforest is a poor historical target. '+cite('2,3'),
bl('How different are the conditions today?','The Sahara spans roughly 9 million km². Much of it averages under 50 mm of rain a year, and some places can miss rain for years. A valley can nevertheless support a tree if a much larger catchment occasionally feeds its roots. '+cite('1,7'))+
box('Observed canopy cover   /   West African sample','<h3>How much ground do tree crowns cover?</h3>'+bars([('Hyper-arid',.1,'0.1%','#b8542c'),('Arid',1.6,'1.6%','#b1843d'),('Semi-arid',5.6,'5.6%','#53816a'),('Sub-humid',13.3,'13.3%','#174d42')],14)+note('Brandt and colleagues mapped woody crowns, including shrubs, larger than 3 m² over 1.3 million km² across several climate zones. These are sample averages. They do not set restoration targets or describe the whole Sahara. '+cite(4)))+
row('Recover damaged land','Use an intact nearby reference with similar soils and runoff to decide what belongs on degraded ground. The right outcome might be more perennial grass, scattered trees, or a functioning wetland.')+
row('Create new green space','A planted grove in an artificially watered location is a new land use. Record the annual input and the service it buys. Separate this area from land that stays green without imported water.')+
row('Keep desert intact','The Sahara supports specialized wildlife and rare trees. Protect natural dunes, migration routes, rock art, open habitats, biological soil crusts and existing waterholes. Bare ground alone is no evidence of degradation. '+cite('5,6,8,22'))+
note('A hectare (ha) is 10,000 m². One square kilometre is 100 ha. A millimetre of water across one hectare is 10 m³.'))
def locator():
 def xy(x,y):return (round(17+(x+20)*11.15,1),round(14+(39-y)*10.4,1))
 def path(pts):return ' '.join('%s,%s'%xy(*p) for p in pts)
 coast=[(-21,9),(-16,9),(-14.6,10),(-15,11.1),(-16.8,12.4),(-16.6,14),(-17.5,14.75),(-16.5,16.3),(-16.15,18.3),(-16.45,19.5),(-16,20.2),(-17.05,20.8),(-16.8,22.3),(-15.9,23.7),(-14.5,26.1),(-13.1,27.7),(-10,29.3),(-9.65,30.5),(-9.85,31.4),(-9.25,32.7),(-6.3,34.4),(-5.9,35.9),(-4.4,35.2),(-2.2,35.1),(0,36),(2.6,36.8),(5,36.9),(7.7,36.9),(9.8,37.3),(10.4,36.8),(11.1,37),(10.6,35.9),(11,35.3),(10,34.1),(10.6,33.6),(12.2,32.95),(13.3,32.86),(15.1,32.3),(15.7,31.3),(17.2,31.04),(18.7,30.3),(19.8,30.5),(20,32.2),(21.7,32.9),(23.1,32.5),(25.2,31.55),(27.3,31.3),(29.2,30.8),(30.4,31.5),(32.4,31.1),(34.6,31.45),(34.9,29.5),(34.4,28.2),(34.2,27.8),(32.45,29.8),(33.75,27.3),(35.2,24.4),(37.1,22.2),(37.2,19.6),(38.4,18.2),(39.5,15.7),(40.9,14),(40.9,9)]
 s='<figure class="plate"><svg class="map" role="img" aria-label="Schematic locator of eight places across northern Africa" viewBox="0 0 698 324"><rect width="698" height="324" fill="#dbe9e6"/><polygon points="'+path(coast[1:])+'" fill="#eee0bf" stroke="#b48b56" stroke-width="1"/>'
 for y in [15,25,35]:
  yy=xy(0,y)[1];s+=f'<path d="M24 {yy} H697" fill="none" stroke="#8f9e89" stroke-dasharray="3 5" opacity=".65"/><text x="4" y="{yy-3}" font-size="10" fill="#41645d">{y}°N</text>'
 for x,y,t in [(327,188,'S A H A R A'),(210,257,'S A H E L'),(384,38,'MEDITERRANEAN'),(28,92,'ATLANTIC')]:
  s+=f'<text x="{x}" y="{y}" fill="#757456" style="font:12px Mono;letter-spacing:1.5px">{t}</text>'
 for n,(x,y,t,align) in enumerate([(-10.1,29.25,'Sidi Ifni',1),(-15.96,18.07,'Nouakchott',1),(.1,27.5,'Touat',1),(8.8,34.4,'Gafsa',1),(6.1,13.5,'S. Niger',1),(21.75,16.8,'Ennedi',1),(27.5,29.6,'Qattara',-1),(32.3,30.5,'Ismailia',1)]):
  a,b=xy(x,y);dx=a+align*15
  s+=f'<circle cx="{a}" cy="{b}" r="10.5" fill="#144d42"/><text x="{a}" y="{b+4.4}" fill="white" text-anchor="middle" font-size="12" font-weight="bold">{n+1}</text><text x="{dx}" y="{b+4.7}" font-size="14" font-weight="bold" fill="#183c34" text-anchor="{"start" if align==1 else "end"}">{t}</text>'
 return s+'</svg><figcaption>Approximate locations on a schematic coastline. Labels indicate broad regions and examples. No administrative boundaries, suitability areas or field permissions are implied.</figcaption></figure>'
pg('Orientation','03   /   A locator for eight starting points','Match the project to the place','Some of the best lessons come from the margins or from neighbouring drylands. Each entry below points to a different source of water or a reason to protect what is there.',
locator()+'<div class="mkey">'+''.join(row(f'<span class="num">0{i}</span> {t}',d+' '+cite(r)) for i,(t,d,r) in enumerate([
('Sidi Ifni, Morocco','Atlantic fog reaches a mountain collector. Strong year-to-year variation makes this a nursery experiment.','36'),
('Nouakchott, Mauritania','Sand threatens settled edges. Use barriers and targeted vegetation where damage is documented.','21'),
('Touat, Algeria','Repair the institutions and channels that share scarce underground water across oasis holdings.','27,28'),
('Gafsa, Tunisia','Restore existing shaded gardens in layers, subject to a firm water limit and working drains.','25,35'),
('Southern Niger','On the Sahelian side, compare farmer-led regrowth with water harvesting on degraded farmland.','9,10,11'),
('Ennedi, Chad','Protect canyon pools and their cultural landscapes. Diverting a pool to water new trees can destroy a refuge.','6'),
('Qattara, Egypt','A below-sea-level basin offers a drop in elevation. Salt accumulation undermines the freshwater case.','47,59'),
('Ismailia, Egypt','Serapium, near Ismailia and east of the core Sahara, demonstrates the possibilities of a municipal outflow.','31')],1))+'</div>')
pg('Orientation','04   /   Reading the 72 proposals','What the labels mean','Each proposal describes a possible project and one way to find out if it deserves to continue. The verdicts and spending bands are my screening judgements.',
table(['Decision|How to use it','Start|A local precedent makes a small, consented start reasonable where conditions match.','Trial|Test an adaptation or an original idea against a cheaper alternative before expansion.','Model|Investigate on paper or in simulations. Physical deployment is premature.','Reject|Do not fund the proposed greening use at the stated scale.'], 'left')+
bl('Capital required to attempt the idea','Letters estimate initial spending on the physical proposal, even for ideas marked Model or Reject. A first study may cost much less. Check local bids, safeguards and lifetime care separately.')+
table(['Class|Illustrative initial spend|Typical scope','A|Below $50,000|A few fields or a village trial','B|$50,000 to under $500,000|A local programme or a specialist pilot','C|$500,000 to under $10 million|A valley project or utility demonstration','D|$10 million to under $1 billion|A district network or major plant','E|$1 billion and up|Regional infrastructure or climate intervention'],'left tight')+
box('How to compare unlike projects','For a model-only idea the letter refers to full physical construction. A study would usually cost far less. A higher letter can buy a larger footprint, more reliable water, or simply more equipment. Compare cost per useful outcome over the same period.','ochre')+
bl('Where each idea comes from','“Method” links to a field practice. “Adapted” marks a new application of a published technique. “Context” cites the setting or risk. “Model” links to a simulation. “Guide idea” marks a proposed experiment without a direct source. Trials, cost bands and verdicts are the author’s judgement.'))
basis_codes="""M9,65 A9 M13 A14,15 G A65,74
M10,11 M12 M12 M19,78 A18,79 A12
M20 C17,20 G G A23 A75,77
C6 A7 C8 A22 M21 C5
M25 A27 M26 M35 A30 A25
M31,63 G G G G G
M36,68 A36 A67 A40 C38 C40,41
A38 A37 A39 C58 G A43,82
A33,84 G A30,41 C23 G C29
M57 G G G G G
C47,59 C48 C41,44 G C2,20 C32,41
A54 S50 S51 C49 A53 G""".split()
assert len(basis_codes)==72
def testlink(t):
 return re.sub(r'\b(pages?) (\d+)(–\d+)?',lambda a:'<a class="jump" href="#p'+a.group(2)+'">'+a.group(0)+'</a>',es(t))
def provenance(n):
 code=basis_codes[n-1]
 lab={'M':'Method','A':'Adapted','C':'Context','S':'Model','G':'Guide idea'}[code[0]]
 return lab+(' '+cite(code[1:]) if code[1:] else '')
for j,g in enumerate(groups):
 a=g['ids'][0];b=g['ids'][-1]
 rows=''
 for k in g['ids']:
  item=ideas[k-1];t,d,c,st,co=[item[x] for x in ['t','d','c','stage','cost']]
  rows+=f"""<article class="idea" data-cost="{co}" data-stage="{st}" data-group="{j}" data-query="{es(t+" "+d+" "+c)}" id="i{k}"><div class="num">{k:02d}</div><div><h3>{es(t)}<span class="badges"><span class="origin">{provenance(k)}</span><span class="tag {st.lower()}">{st} &nbsp; / &nbsp; {co}</span></span></h3><p>{es(d)}</p><p class="check"><b>Test</b> &nbsp; {testlink(c)}</p></div></article>"""
 pg('Proposal catalogue &nbsp; / &nbsp; '+str(j+1).zfill(2),f'{a:02d} to {b:02d} &nbsp; / &nbsp; {g["where"]}',g['title'],g['sub'],f'<div class="collection">{rows}</div>','cat',g['s'],'Further reading')
assert len(pages)==17

pg('Worked designs &nbsp; / &nbsp; 01','Farm restoration   /   Proposals 01 to 12','How I would spend the first $1m',
'Price up to 1,300 distinct hectares for five years. Start with all 300 ha of regrowth and half the earthworks. Expand after local users agree access and price the return work. See research chapter 51.',
table(['Treatment|Area|Rate per ha|Direct cost','Farmer-managed regrowth|300 ha|$100|$30,000','Crop half-moons|400 ha|$448|$179,200','Zaï planting pits|300 ha|$418|$125,400','Stone bunds|200 ha|$581|$116,200','Pasture half-moons|100 ha|$653|$65,300','Direct total|1,300 ha|Mixed basis|$516,100'],'tight',strong=(6,))+
note('FAO cites an older Niger estimate of $20/ha for family labour. I allow $100/ha total for five years. Earthwork rates use 2022 sheets priced in dollars in 2024. Bunds and pasture half-moons include trees, replacements and three years of guarding. '+cite('65,12'))+
box('Five-year budget   /   constant dollars','<p class="math">$516,100 direct + $233,328 upkeep + $250,572 shared = $1m</p><p>Allow 12% of $486,100 each year in years 2–5 for separate upkeep. Check for overlap and reprice locally. Regrowth already includes care. Set aside $120,000 for training and access, $80,000 for monitoring and $50,572 for contingency. Land purchase is excluded.</p>')+
bl('Pay for a result that lasts','Count a hectare at year five if its agreed outcome beats a matched comparison by 20% without material harm to soil, access or downstream flows. Set an absolute threshold near zero. Report each treatment separately.')+
multi(stat('90% · 1,170 ha','$855','per qualifying hectare'),stat('60% · 780 ha','$1,282','per qualifying hectare'),stat('30% · 390 ha','$2,564','per qualifying hectare'),cl='block line')+
box('Two different comparisons in Niger','At 18 sites, peak satellite greenness rose 49.7% on average after construction. In seven pairs, mean greenness on earlier-treated plots was about 25% above later-treated controls. Neither result measures yield or income. A separate trial found training improved adoption. '+cite('11,10'),'ochre'))
pg('Worked designs &nbsp; / &nbsp; 02','Water harvesting   /   Proposals 07 to 17','How far can one storm reach?',
'The land sending water and the land receiving it must both be on the map. A small green patch can depend on a large, apparently bare slope. Never count them both as restored by the same water.',
box('Illustration   /   One season on a 1,000 ha catchment','<p class="math">1,000 ha × 100 mm × 10 = 1,000,000 m³ of rain</p><p>Assume 20% runs off. Leave half the runoff for downstream needs and use only 75% of the intercepted share at the roots.</p>','highlight')+
'<div class="block">'+bars([('Rainfall',100,'100%','#174d42'),('Runoff',20,'20%','#307365'),('Diverted',10,'10%','#b9873b'),('At roots',7.5,'7.5%','#b8542c')],100)+'</div>'+
note('Bars show fractions of gross precipitation on the contributing ground. The rest can infiltrate, evaporate, continue downstream or enter storage. A real permit could allow no diversion at all.')+
bl('Where the water goes','The resulting 75,000 m³ supplies an extra 150 mm to 50 separate hectares, a 20-to-1 donor-to-receiver ratio. Rain directly on those 50 ha is outside this calculation. A farmer still has to check whether the combined amount arrives when needed.')+
table(['Season|Rain|Runoff share|At roots|Area at +150 mm','Illustration|100 mm|20%|75,000 m³|50 ha','Same rain, less runoff|100 mm|8%|30,000 m³|20 ha','Dry, less runoff|50 mm|8%|15,000 m³|10 ha','Rainless|0 mm|0%|0 m³|0 ha'],strong=(3,))+
box('Design change after the dry test','Ten hectares can receive a supplement in the dry example. A rainless season supplies zero. Plant perennials only where they can survive without this diversion or have an independently funded backup. Use surplus runoff for seasonal forage.','ochre')+
note('The Negev examples on <a class="jump" href="#p40"><b>page 40</b></a> used similar areas. Estimate local flow and losses storm by storm. Runoff can fall as soil recovers. '+cite('17,19,20,30,75')))
pg('Worked designs &nbsp; / &nbsp; 03','Desert interior   /   Proposals 13 to 30','Two ways to save a real oasis',
'Follow the water upstream to the valley and downstream to the salt outlet. Repairing both can matter more than planting another row of palms.',
bl('1. Catch part of an occasional flood','Consider a hypothetical 40 km² rocky catchment with a 20 mm storm. If 15% runs off, 120,000 m³ reaches the valley. With prior claims and environmental flows protected, suppose 30% can be diverted and 60% of that reaches plant roots.')+
box('Water from a single flood','<p class="math">120,000 m³ × 0.30 × 0.60 = 21,600 m³</p><p>That supplies one 100 mm pulse to <b>21.6 ha</b>. In a year with no such storm, this system supplies zero. Start with flood-adapted trees and temporary forage. Keep the floodway open and use professional hydraulic review.</p>')+
bl('2. Stop salt accumulating quietly','Take an existing garden receiving 8,000 m³/ha in one year. If total dissolved salts average 1 gram per litre, irrigation imports 8 tonnes of salt per hectare that year. Evaporation removes water while leaving most salts behind.')+
table(['Dissolved salts in irrigation water|Water supplied|Gross salt input','0.5 g/L|8,000 m³/ha|4 t/ha','1.0 g/L|8,000 m³/ha|8 t/ha','2.0 g/L|8,000 m³/ha|16 t/ha'])+
note('Salt imported is not necessarily salt retained. Measure exports in drainage and harvest, plus groundwater exchange. Crop tolerance, sodium hazards and water-table depth need a local assessment. '+cite(35))+
box('Which water is actually renewable?','UNECE reported withdrawals of 3.1 km³ in the North Western Sahara Aquifer System in 2017, roughly three times natural recharge. The Nubian system is largely fossil water. An annual right to pump does not establish an annual replacement supply. '+cite('28,29'),'highlight')+
note('Work with customary water measurers, downstream users and hydrogeologists before reallocating flow. Morocco’s Middle Drâa and Algeria’s foggaras show why rights and institutions belong in the site survey. '+cite('24,27')))
pg('Worked designs &nbsp; / &nbsp; 04','Municipal woodland   /   Proposals 31 to 36','A forest sized for the hottest months',
'Egypt’s Serapium study describes a 210 ha plantation beside a municipal treatment works. It establishes a real precedent for trees in desert conditions. The water supply, species and exposure controls must be designed again at every site. '+cite('31,34'),
bl('Start at a hypothetical outfall','Assume a utility can commit 10,000 m³/day after existing users and ecological flows. Count 90% of a year for availability. This leaves 3.285 million m³/year for irrigation. The figures below are gross allocations at the plant, inclusive of assumed losses.')+
table(['Annual intensity|Annual area limit|What the number represents','8,000 m³/ha|411 ha|Sparse, lower-demand scenario','15,000 m³/ha|219 ha|Design case for this exercise','28,571 m³/ha|115 ha|Implied by an Egyptian planning target'],'tight',strong=(2,))+
note('The high case divides an Egyptian programme target of 2.4 billion m³/year by 84,000 ha. Its use here is illustrative. See <a class="jump" href="#p41"><b>page 41</b></a> for the Shafdan comparison. '+cite(32))+
box('Peak supply changes the answer','<h3>6,000 m³/day ÷ 80 m³/ha/day = 75 ha</h3><p>Assume the hottest 90 days deliver only 6,000 m³/day and demand reaches 8 mm/day gross. Keeping 219 ha would require 1.04 million m³ of additional water over that period. Without storage, 75 ha is the tighter limit.</p>','highlight')+
bl('Choose a smaller permanent core','The wider test on page 35 gives ceilings of 45 ha without a reserve, 40.5 ha with 10% held back, and 27 ha in a hotter drought with the reserve. Start with 5 ha. Use 25 ha as a provisional permanent cap and plant up to 15 additional hectares seasonally when supplies allow.')+
box('The recurring bill','At 15,000 m³/ha/year, 25 ha uses 375,000 m³/year. The World Bank’s $0.30–0.55/m³ levelised range for non-potable treatment implies <b>$112,500–206,250/year</b> before collection, distribution, land, monitoring and woodland care. Contract separately for drought costs and seasonal use. '+cite(33),'ochre')+
note('Require safe treatment, automatic diversion on failure and a funded outage plan. Screen for invasive species and protect workers, neighbours and groundwater. '+cite('34,35,65')))
pg('Worked designs &nbsp; / &nbsp; 05','Coastal district   /   Proposals 43 to 52','Keep the sea near the coast',
'The Souss-Massa agriculture chamber describes a 4.48 billion dirham project for drinking water and a target of 15,000 irrigated hectares in Chtouka. The target differs from the area actually supplied in a given year. See research chapter 19. '+cite(43),
bl('A different, smaller concept','Model a plant rated for 25,000 m³/day of fresh product and running at 90% annual utilization. It produces 8.21 million m³/year. Agree the public share first and retire displaced pumping rights before considering any additional cultivation.')+
table(['Proposed allocation|Share|Annual product|Example service','Public supply|50%|4.11 million m³|First priority','Existing farms|30%|2.46 million m³|411 ha at 6,000 m³/ha','Shade and nurseries|20%|1.64 million m³|110 ha at 15,000 m³/ha'])+
note('Rounded annual equivalents before peak-flow constraints. The last two intensities are illustrative gross product allocations. Do not count future wastewater twice in these initial allocations.')+
multi(stat('Plant energy','28.7 GWh','per year at 3.5 kWh per m³, before inland pumping.'),stat('Feed intake','18.25 million','m³ of seawater per year at a 45% freshwater recovery rate.'),stat('Concentrate','10.04 million','m³ of brine per year. Assess the plume, heat and chemicals.'),cl='block line')+
bl('Would the crops pay for it?','At a sample $1/m³ plant-gate price, the farms spend $6,000/ha each year on water alone. At a hypothetical net contribution of $0.50 per kg before water and fixed costs, a farm needs 12 tonnes/ha of saleable output just to pay that bill. Shade is a public service and needs its own payer.')+
box('Alternative worth testing first','Try a low-cost shade house and a solar-shaded nursery beside existing supply. Expand the more complex design only if its output, heat protection and water savings cover its extra capital and maintenance. Pause for marine harm, household shortages or unchanged well pumping.','ochre'),
sources='30,37,38,39,41,42,44')
pg('Worked designs &nbsp; / &nbsp; 06','Coastal air   /   Proposals 37 to 42','How much forest fits in a cloud?',
'A fog net is a useful machine in a very particular place. At an operational site in Morocco’s Sidi Ifni province the three reported annual means differed almost fourfold. '+cite(36),
bl('What 1,000 m² of mesh might deliver','Use the reported annual averages, 365 days for comparison and an assumed 80% collection-to-use fraction. Linear scaling ignores sheltering between nets, wind damage and site differences.')+
'<div class="block">'+bars([('2020 · 1.6 L',467,'467 m³','#b25734'),('2021 · 6.0 L',1752,'1,752 m³','#174d42'),('2022 · 3.9 L',1139,'1,139 m³','#448675')],1800)+'</div>'+
note('Left labels are litres per m² of mesh per day. Right labels are illustrative annual usable volumes. The Moroccan scheme served households. No existing water is assumed available for diversion.')+
box('Poor-year design','<h3>About 0.093 ha or 4,670 starter plants</h3><p>At an illustrative 5,000 m³/ha/year, 467 m³ covers about 934 m². An alternative is a nursery allowance of 100 litres per seedling. That supplies about 4,670 seedlings for one cycle, before post-transplant losses. These uses compete.</p>','highlight')+
bl('Two years can miss the lean season','Sizing a nursery from the poorer of 2021 and 2022 would use 3.9 L/m²/day. That is 2.44 times the 2020 rate of 1.6. A nursery promising 1 m³/day through 60 fogless days needs at least 60 m³ of usable storage.')+
bl('Compare a powered water harvester','A hypothetical unit at 0.25 kWh/litre consumes 250 kWh/m³, about 71 times the example desalination plant’s 3.5 kWh/m³ before transport. Fog nets instead intercept droplets already in the air. '+cite('40,41'))+
box('Proposed monitoring rule for proposal 37','Collect at least five years of daily data and compare with longer weather records. Extend the pilot if it misses drought. Check prolonged gaps, mesh damage and a zero-yield season. Preserve household supply before committing nursery stock. '+cite('36,68'),'ochre'))
assert len(pages)==23

pg('Scale tests &nbsp; / &nbsp; 01','Desalination   /   Proposal 66','One percent of what kind of green?',
'One percent of the Sahara is about 90,000 km², or 9 million hectares. The illustrative irrigated woodland uses four times the sparse-cover rate. Rain-fed Yatir on <a class="jump" href="#p39"><b>page 39</b></a> uses a different water source. Neither rate guarantees a particular ecosystem. '+cite('1,32,46'),
table(['Annual demand on 1%|Sparse cover|Irrigated woodland','Net gap at roots|300 mm|1,200 mm','Gross supply per ha|3,750 m³|15,000 m³','Gross freshwater|33.75 km³|135 km³','Electricity|152.6 TWh|610.5 TWh','Water bill|$35.8bn|$143.3bn'],'tight',strong=(3,5))+
box('Woodland calculation','<h3>9 million ha × 15,000 m³/ha = 135 km³ a year</h3><p>Both examples assume 80% water efficiency. The woodland rate is already gross. Use 3.5 kWh/m³ to desalinate and 1.022 kWh/m³ to pump through 300 m of head at 80% pump efficiency. The $1/m³ plant price includes desalination energy. Add only pumping at $0.06/kWh.</p>','highlight')+
bl('Change the area while keeping sparse cover','At 300 mm of extra water, one percent requires about 1,028 plants rated for 100,000 m³/day at 90% utilization. The table below applies that same sparse-cover intensity at other scales.')+
table(['Sahara share|Area, km²|Gross km³/yr|Energy, TWh/yr|Water bill/yr','0.01%|900|0.338|1.53|$358m','0.1%|9,000|3.375|15.3|$3.58bn','10%|900,000|337.5|1,526|$358bn','100%|9,000,000|3,375|15,261|$3.58tn'],'tight')+
note('Water bills exclude pipeline and storage capital, distribution maintenance, land, planting and ecological mitigation. The full sparse-cover case uses about 49% of 2024 world electricity generation. '+cite('41,45')))
pg('Scale tests &nbsp; / &nbsp; 02','Physical and economic sensitivity   /   Proposals 51 and 66','What if energy gets very cheap?',
'At 90,000 km², these scenarios vary the extra depth around the 300 mm sparse-cover case. The 1,200 mm woodland case on page 24 lies outside this range.',
table(['Assumption or result|Favourable|Central|Demanding','Additional net depth|100 mm|300 mm|600 mm','Water efficiency|90%|80%|70%','Total pumping head|50 m|300 m|800 m','Plant energy, kWh/m³|2.5|3.5|6.0','Plant price, $/m³|$0.50|$1.00|$1.90','Fresh product, km³/yr|10.0|33.75|77.14','Electricity, TWh/yr|26.7|152.6|673.1','Water bill, $bn/yr|5.10|35.82|159.18'],'tight',strong=(6,7,8))+
note('Assumed pump efficiency 80% and electricity $0.06/kWh in all columns. Electricity assumptions span the IEA’s broad range. The $0.50–1.90/m³ range comes from World Bank figure 16. The scenarios carry no probabilities. '+cite('33,41'))+
bl('The high cost of moving water','Pumping one cubic metre through H metres of total head requires 9.81 × H ÷ (3,600 × pump efficiency) kWh. At 300 m this adds 1.02 kWh/m³. Head includes friction. A long route can be expensive even on a flat plain.')+
box('A pipe large enough to stand in','At 1.5 m/s, a pipe of 2 m internal diameter carries about 4.71 m³/s. At 90% utilization that is 0.134 km³/year. The central example needs the equivalent of <b>253 such pipes</b> in parallel. At an assumed Darcy friction factor of 0.018, 100 km of that pipe consumes about 103 m of head. An actual route requires a hydraulic survey.')+
bl('Capital is a different question','At a historical Mediterranean average of $1.2m per million litres/day of capacity, central plant capacity alone would scale to about $123bn in 2016 dollars. That extrapolation ignores site constraints and learning. Do not add it to a water price already recovering capital. '+cite(42))+
note('At a hypothetical zero plant price, pumping electricity in the central case still costs $2.07bn/year. Water rights, salt, maintenance, transmission and ecological costs remain.'))
pg('Scale tests &nbsp; / &nbsp; 03','Inland sea   /   Proposals 61 to 65','The sea that leaves its salt behind',
'Egypt’s Qattara Depression sits below sea level. The attraction is real. Water flowing downhill can make electricity. In May 2026, Ahram Online reported that Egypt had dropped a seawater scheme after an economic and environmental review. '+cite('47,59'),
bl('Try a much smaller imaginary lake','For simple arithmetic, use a 1,000 km² lake with 2 m of net evaporation per year. Hold water level constant, ignore seepage and suppose all replacement flow is seawater at 35 kg of dissolved salt per m³. A real basin would need site-specific data.')+
multi(stat('Replacement water','2 km³','each year to maintain the surface level.'),stat('Salt imported','70m tonnes','each year without an outlet, including any salt that precipitates.'),stat('Hydropower','0.46 TWh','per year at 100 m of head and 85% conversion efficiency.'),cl='highlight')+
bl('Can the turbine pay for the forest?','The idealized annual output is 463 GWh. At 3.5 kWh/m³ this powers about 0.132 km³ of desalination before pumping and losses. That is under 7% of the lake’s evaporated volume. The assumed head is fixed for illustration. Real head would change as a basin fills.')+
box('The rain test','Even granting that 10% of the lost vapour falls as <b>additional</b> rain on a chosen 10,000 km² downwind area, the gain is only 20 mm/year. The 10% share is hypothetical. Wind can export the vapour or shift rainfall away from other places.','ochre')+
bl('A version worth investigating','Model seasonal freshwater spreading over a damaged floodplain with existing water rights. Compare it with an off-channel recharge basin and with leaving the flood alone. Seasonal wetlands may deliver habitat benefits even when they cannot support a forest. '+cite('20,23'))+
note('At 45% reverse-osmosis recovery, an inland plant needs 2.22 m³ of seawater per m³ of product and leaves 1.22 m³ of concentrate. A return line would add to the inbound pipe burden. Desalting at the coast avoids that round trip but still needs a marine assessment. '+cite(44)))
pg('Scale tests &nbsp; / &nbsp; 04','Climate feedback   /   Proposals 67 to 72','Can enough green land make rain?',
'Vegetation changes reflected sunlight, surface roughness and how heat and moisture enter the air. A Sahel study traced late-season effects primarily to moisture recycling. A change here may affect rainfall in another region. '+cite('2,3,60'),
row('Observed from orbit','Over 20 years, cloud enhancement was strongest over the largest fifth of protected areas in one study, above 121 km². That cut-off describes this sample. Clouds need not deliver rain. '+cite(54))+
row('Simulated at scale','In one Great Green Wall simulation, Sahel summer rainfall rose 22%. In a separate irrigated Sahara model, 319 mm of annual rain equalled 26% of annual evapotranspiration (1,238 mm). These measure different effects. '+cite('53,55'))+
row('Possible side effects','One model produced more rain with giant wind and solar farms. Another projected harms in distant regions, including Amazon drying. Changing Saharan dust also changes nutrient transport across the Atlantic. '+cite('50,51,52'))+
box('The experiment I would fund','<h3>Would a branching pattern beat a solid green belt?</h3><p>Match existing projects by rainfall history, soil, terrain and initial cover. Compare scattered groves, wadi corridors and continuous blocks with equal treated area. Measure rain gauges, evaporation, streamflow, clouds and downwind rainfall over multiple seasons.</p><p>In parallel, simulate the same patterns with several climate models. Taper irrigation to zero, then run for decades. Test for lost cover, depleted groundwater, remote drying and displaced dust. Publish failures as well as successes.</p>','highlight')+
bl('The decision today','Assign zero rainfall credit in operating budgets. Local feedback could be valuable even if the whole desert never becomes self-sustaining. Cloud seeding requires suitable existing clouds and cannot create the missing regional moisture supply. '+cite(49)))
pg('A programme to try &nbsp; / &nbsp; 01','Ten-year vision   /   Proposals 01, 13, 31 and 53','A thousand landscapes, a hundred towns',
'The African Union launched the Great Green Wall in 2007. Its strategy now connects restoration with livelihoods and climate resilience. This independent illustration follows that approach. It has no official funding commitment. '+cite(66)+'',
bl('1. A thousand rain-fed landscapes','A thousand full packages at $1bn offer 300,000 ha of regrowth plus 1 million ha of earthworks. At 60% success, 780,000 ha qualify, or 7,800 km². Starting with half the earthworks gives 4,800 km² at the same rate. Most sites would lie in the Sahel.')+
bl('2. A hundred towns with working water systems','Start at 5 ha per town and expand only after summer trials. At 25 permanent hectares each, 100 towns would irrigate 25 km² using 37.5 million m³/year at the base rate. Treatment alone costs $11.25m–20.63m/year. Temporary planting and drought needs require separate funding.')+
bl('3. A hundred valleys that can flood safely','Invite catchments to bid for monitoring and limited works on a $2m allowance each, or $200m in all. Require a no-build alternative, verified rights and a gauge downstream. Count actual qualifying ground after floods. Do not promise hectares in advance.')+
box('One possible funding envelope','Allow $5m per town at existing utilities. Proposal 53 therefore falls in class D. Combining $500m for towns, $1bn for landscapes, $200m for valleys and $300m for oversight, learning and contingency gives <b>$2bn in initial programme allowances</b>. New treatment plants, land purchases and long-term operating costs are outside this sum.','highlight')+
bl('Release funds in stages','Years 1–2 would establish the first sites and consent procedures. Years 3–5 would compare dry-season results with controls. Years 6–10 would replicate only successful approaches, with maintenance funded beyond the grant. Late projects need evaluation after year ten.')+
note('A portfolio in the Sahel cannot be assumed accessible or safe everywhere. Conflict has sharply reduced accessible restoration areas in published scenarios. Let local partners defer or decline unsuitable sites without losing access to other support. '+cite('15,16')))
pg('A programme to try &nbsp; / &nbsp; 02','Budget ladder   /   Independent alternatives','What different budgets could buy',
'Each spending plan stands alone. Each has a tangible first result. Start at the smallest scale that answers the question and stop when the answer is unfavourable.',
row('$10,000','<b>Compare three ways to revive one field.</b> Use $3,000 for paid labour and training, $2,000 for field materials, $2,000 for consent and mapping and $3,000 for follow-up. Compare regrowth, half-moons and existing practice over two wet seasons. Keep all labour on the ledger.')+
row('$100,000','<b>Find out if an oasis is losing water or accumulating salt.</b> Allocate $25,000 to rights and channel mapping, $35,000 to meters and soil tests, $20,000 to one repair and $20,000 to an independent recheck. Produce a seasonal balance before adding any date palms.')+
row('$1 million','<b>Try a local restoration portfolio.</b> Offer 300 ha of regrowth and 500 ha of earthworks first. Test the full page 18 allowance only after repricing wages, material renewal, transport and care.')+
row('$10 million','<b>Try one municipal forest and a rain-fed comparison.</b> Allow $5m for the town connection and storage, $1.05m for five years of treatment at the 25 ha base demand, $1m for a separate farm district and $2.95m for care, monitoring and drought contingencies. Require committed future operating funds.')+
row('$100 million','<b>Learn across climates.</b> Allocate $50m to 50 farm packages, $20m to 10 valleys and $15m to three existing utility connections. Keep $15m for monitoring, contingencies and regional climate research. Town operations must be funded separately.')+
row('$10 billion','<b>Make longevity the test.</b> Reserve $2bn for the conditional programme on page 28, $3bn for independently appraised water and sanitation improvements and $5bn for maintenance, drought reserves and future rounds. Leave money unspent if rights or hydrology fail.')+
box('Who should pay?','Farmers and herders should have a say in how public restoration money is used. Utilities need contracted income for service. Commercial farms must show margins after water costs. Public shade and habitat conservation need public or philanthropic budgets. Assume no carbon-credit revenue.','ochre'))
pg('A programme to try &nbsp; / &nbsp; 03','Field protocol   /   A replicable first round','What would convince us to expand?',
'Run a small portfolio before replicating anything. Aerial images can guide the survey. Verify harvests, shade and access after drought on the ground.',
bl('First 90 days','Seek invitations from a farm cooperative, a pastoral association, an oasis water council and a utility. Map downstream claims, informal use, protected sites and withdrawal rights. Agree compensation and a grievance process in local languages. Reject sites with unresolved access or safety risks.')+
bl('Before the first intervention','Record rainfall history, vegetation, groundwater, water quality and costs. Agree one primary outcome per site and matched comparison plots. Screen invasive species with local ecologists. Use suitable native stock, survey beyond plot edges and stop planting if it spreads into sensitive habitat. '+cite(65)+'')+
table(['Site|Primary outcome|Safeguard that can stop expansion','Farm or pasture|Yield or dry-season forage per ha|Lost access, soil damage or displaced grazing','Wadi|Native recruits surviving dry seasons|Lower flows breach agreed downstream floor','Oasis|Value per m³ consumed|Rising salts or declining water table','Town|Useful shaded hours per m³|Treatment failure or unfunded summer water'],'left')+
bl('After every wet and dry season','If treated cover rises from 10% to 19% and control cover from 10% to 14%, the difference in changes is five percentage points. Attributing it to treatment requires comparable underlying trends and no unequal shocks or spillovers. Report rainfall, sample sizes and uncertainty.')+
box('Proposed decision rule, adjustable before launch','Replicate only if the agreed useful gain survives three dry seasons, no safeguard fails and the cost per outcome beats a credible local alternative. If there was no difficult season, extend observation. Stop immediately for unsafe water. Do not wait years to respond to harm.','highlight')+
note('Set minimum sample size from baseline variability and the smallest worthwhile benefit. A handful of sites can test delivery and safety but cannot settle a regional climate claim.'))
pg('A programme to try &nbsp; / &nbsp; 04','Review record   /   What changed','Seven revisions after testing the ideas',
'Each revision below follows from a physical calculation, a field precedent or a competing use of the land. This desk review uses published evidence and illustrative scenarios. Field surveys, community decisions and engineering review would come next.',
row('01   Tree density','<b>Changed the target to a locally appropriate mix.</b> The very low observed canopy of hyper-arid sites and Algeria’s experience with pine planting make a single tree-density target misleading. '+cite('4,56'))+
row('02   Grazing','<b>Replaced permanent exclusion with negotiated resting periods.</b> Reported tensions around fenced plots in Senegal make displacement a failure condition. '+cite('14,15'))+
row('03   Rain harvesting','<b>Separated donors from recipients.</b> The catchment supplies 50 ha in one scenario, 10 ha in the dry case and zero without rain. Perennial planting needs drought tolerance or a verified backup.')+
row('04   Town woodland','<b>Cut the permanent plan to 25 ha.</b> The 219 ha annual limit falls to 75 ha at summer peak, then 27 ha under the hotter drought with a 10% reserve. Begin with 5 ha.')+
row('05   Fog','<b>Moved the first investment from open forest to seedlings.</b> The measured poor year would supply under one tenth of a hectare at the sample rate. A nursery can distribute the benefit much more widely if rain sustains the seedlings later.')+
row('06   Cheap water','<b>Separated production cost, pumping and construction.</b> Added energy only for conveyance to a plant-gate price that already pays for desalination. Salt discharge and drainage remain constraints even under low prices.')+
row('07   Rain feedback','<b>Removed hoped-for extra rain from every budget.</b> Keep the most interesting hypothesis alive through observations and models. Require independent replication and review of impacts outside the target area. '+cite('50,51,53,54,55'))+
box('My verdict','Back local regrowth where roots persist. Page 18 funds 300 ha at $100/ha over five years. The clearest route to real woodland inside the desert is a small, well-run reuse system. The wild idea most worth investigating is whether the shape of restored land changes rainfall.','ochre'))
assert len(pages)==31
pg('Second review &nbsp; / &nbsp; 01','Field evidence   /   Cross-checking the shortlist','Do trees actually survive?',
'Four projects help distinguish the ability to get a plant started from the ability to keep it alive. None justifies ordering a single species for the entire desert.',
bl('Burkina Faso  /  The same earthwork, different outcomes','Bayen and colleagues followed 522 seedlings at one fenced site for 20 months. Only the half-moons had survivors. Neither standard planting nor zaï pits without organic amendments kept seedlings alive in this trial. '+cite(61))+
box('Reported survival in half-moons','<div>'+bars([('A. nilotica',62.5,'62.5%','#1c564a'),('A. tortilis',28.57,'28.6%','#50886e'),('J. curcas',10.71,'10.7%','#ac6334')],100)+'</div>'+note('The rates for Acacia nilotica, Acacia tortilis and Jatropha curcas do not match whole counts out of the 54 plants per species implied by the design. These results do not predict crop yields.'))+
row('Senegal','Only three of ten indigenous species showed moderate survival in a two-year Ferlo test. One species dominated the abundant natural regrowth. Try protecting existing roots and adding small numbers of locally suitable missing species. '+cite(62))+
row('Algerian Sahara','At separate Algerian sites, estimated aboveground biomass of seven- and ten-year-old eucalyptus was higher with fresh water. Sorghum biomass was higher with treated water. Site differences could also explain part of the result. '+cite(63))+
row('Morocco','At Ouarzazate, reservoir water was already in demand for town supply, irrigation and energy infrastructure. UNEP documented wastewater use for a greenbelt. A reported planting area cannot establish present survival or permanent water availability. '+cite(64))+
box('How this changes procurement','Fund small, traceable batches from local nurseries. Pay for care and verified survival through dry seasons. Report species separately so the success of one cannot conceal the failure of others.','ochre'))
pg('Second review &nbsp; / &nbsp; 02','Original design   /   The same 90,000 km² boundary','How green should one percent be?',
'Imagine a large programme spanning 90,000 km². Only part of that area might receive water. These alternative layouts change water demand by a factor of 600 within the same boundary.',
table(['Strategy|Area watered|Gross m³/ha/yr|Gross km³/yr','Sparse cover throughout|90,000 km²|3,750|33.750','Sparse corridors|900 km²|3,750|0.3375','Town woodlands|37.5 km²|15,000|0.05625'],strong=(3,))+
note('Three alternative designs. The first two assume 300 mm net and 80% efficiency. The last uses a much higher gross allocation for intensive shade. The other land remains unclassified until surveyed.')+
bl('Make the last option concrete','Assume 150 towns can each support 25 permanent hectares. That is 37.5 km² using 56.25 million m³/year at the base rate. Treatment alone costs $16.88m–30.94m/year. This separate illustration needs site verification. It excludes any seasonal surplus.')+
box('How much shade could one town buy?','Split 25 ha into 12 ha of grove, 8 ha of school and market grounds and 5 ha of planting strips. Five hectares gives 5 km of strips averaging 10 m wide. Use water approved for public access and measure actual shade and pedestrian use.','highlight')+
bl('What happens between settlements?','Survey for recoverable grassland, storm-fed acacia stands and previously blocked channels. Repair only proven damage. Map intact desert and routes for wildlife and pastoral users as explicit protection areas. Do not irrigate the intervening sand just to join dots on a map.')+
box('Publish four separate figures','Report the programme boundary, area actively irrigated, area independently recovering without irrigation and area protected intact. Overlaps must be mapped. In the town scenario, only 37.5 km² is counted as irrigated and the newly self-sustaining area starts at zero.','ochre'))
pg('Second review &nbsp; / &nbsp; 03','Sensitivity analysis   /   243 combinations','When does the giant scheme fit?',
'Test 90,000 km² against $10bn a year for water and 100 TWh for electricity. The grid centres on sparse cover. The separate woodland example needs 1,200 mm net, above the entire range tested.',
bl('Vary five inputs independently','Take all combinations of 100, 300 or 600 mm of extra water, 70%, 80% or 90% water efficiency, 50, 300 or 800 m of head, 2.5, 3.5 or 6 kWh/m³ for desalination, and $0.50, $1 or $1.90 per m³ plant price. Keep pump efficiency at 80% and power at $0.06/kWh.')+
table(['Net gap|Cases|Within $10bn|Within 100 TWh|Within both','100 mm|81|27|78|26','300 mm|81|0|6|0','600 mm|81|0|0|0','All cases|243|27|84|26'],strong=(4,))+
note('A full factorial sensitivity test using the formulas on pages 24 and 25. Each combination counts once, regardless of likelihood. Production price and electricity intensity may be related at actual plants.')+
box('The hard limit is visible without a simulation','<h3>At 300 mm, even the best price misses the cap.</h3><p>Delivering 27 km³ net at 90% efficiency takes 30 km³ of product. At $0.50/m³ the annual cost is $15bn before the first uphill pump. Every passing case uses the lowest deficit and the lowest plant price.</p>','highlight')+
bl('How far could $10bn go in the central case?','At $1.0613/m³ including lift, that budget buys roughly 9.42 km³ gross. At 80% efficiency it covers about 25,100 km² at the assumed 300 mm gap. The corresponding electricity use is about 42.6 TWh. This excludes the land and distribution network.')+
box('A better use of the first engineering study','Map sites where the naturally supplied share is high enough to leave a small residual gap. Compare the same water budget at those locations and at the nearest towns. A cheaper membrane cannot change a large deficit into a small one.','ochre'))
pg('Second review &nbsp; / &nbsp; 04','Reliability analysis   /   72 summer-peak scenarios','How much woodland can a town promise?',
'Use 25 ha as a provisional permanent cap. Start with 5 ha. Test the hottest months, a supply disruption and the quality of treated water before contracting for more trees.',
bl('Which scenarios qualify?','Cross three annual supplies (2.4, 3.285 and 3.65 million m³), three summer flows (4,500, 6,000 and 7,500 m³/day), three annual demands (12,000, 15,000 and 28,571 m³/ha) and three summer demands (60, 80 and 100 m³/ha/day). In nine of 81 cases the cool season would have higher daily demand. Exclude these from this summer-peak test.')+
box('Cases meeting demand before holding back a reserve','<div>'+bars([('45 ha',72,'72 / 72','#184e43'),('50 ha',63,'63 / 72','#33745e'),('60 ha',54,'54 / 72','#6b8964'),('75 ha',45,'45 / 72','#ae733c'),('219 ha',0,'0 / 72','#b8542c')],72)+'</div>'+note('Check 90 summer days and 275 cooler days separately. No seasonal transfer or rainfall credit. The counts measure performance across these scenarios only.'))+
bl('Make room for drought and outages','The tightest summer gives 4,500 ÷ 100 = 45 ha with no reserve. Holding back 10% cuts that to 40.5 ha. If summer flow also falls 20% and demand increases 20%, the limit drops to 27 ha.')+
box('The hotter drought','<h3>4,500 × 0.8 × 0.9 ÷ (100 × 1.2) = 27 ha</h3><p>At 25 ha, peak use is 3,000 m³/day. After the reserve, 240 m³/day remains. Three days of backup requires 9,000 m³ before losses. Secure this separately from seasonal allocations.</p>','highlight')+
note('Allow at most 15 additional hectares of short-lived crops when metered surplus permits. Shut these off first during drought. Use the explorer to test a worse year or a larger reserve.'))
assert len(pages)==35

pg('Field cards &nbsp; / &nbsp; 01','The smallest bet   /   Existing farms only','What could you do with $100?',
'If a farmer already wants to try regrowth, start with a notebook, permission and a piece of ground where trees used to grow. These are sample spending caps. Wages, tools and transport have to be priced locally.',
box('At little or no cash cost','Walk the field together after rain. Count resprouting stems in similar patches, ask which species people value and mark photo points using existing landmarks. Ask who grazes or harvests here later in the year. Leave intact habitat and disputed land alone. Time still has value.','highlight')+
bl('$100  /  Protect a few existing shoots','Example split: $15 for reusable markers, $25 for tool hire and $60 for paid field time. If the local rate buys less time, shrink the test. Pair similar clumps. Protect one in each pair with local agreement, and leave the other under normal management. Do not deny anyone access to a shared resource.'.replace('Example split: ', 'Allow '))+
bl('$1,000  /  See whether a seedling needs a gadget','Allow $300 for locally appropriate planting stock and guards, $350 for labour, $150 for watering equipment and $200 for follow-up. Compare a clay pot, a woven shade screen and ordinary care using equal recorded water. Try it only where there is already a water allocation. '+cite(57))+
bl('$5,000  /  Compare three ways to spend the labour','Allocate $2,500 to field labour, $750 to tools, $750 to local training and $1,000 to follow-up visits. Test natural regrowth, selected small rain catchments and a mixed treatment on matched damaged plots. Keep comparison plots under the usual practice.')+
box('Record enough to learn something','<p>For each small plot, log area, species, starting count, water supplied, rain events, paid and unpaid hours, harvest, surviving plants after the dry season and any lost grazing days.</p><p><b>Compare added cost per extra survivor.</b> If treated and usual-care plots start with the same count and have 18 and 13 survivors, $100 of additional cost buys five extra survivors at $20 each. If there is no gain, report that plainly.</p>','ochre')+
note('Small demonstrations can rule out awkward or costly methods. Larger replicated trials are needed before attributing an effect or betting a region’s budget on it.'))
pg('Field cards &nbsp; / &nbsp; 02','The power-first bet   /   A hard engineering ceiling','What could one gigawatt buy?',
'Imagine dedicating a 1 GW solar fleet entirely to seawater desalination and transport. An assumed 25% capacity factor yields 2.19 TWh annually. How much irrigated land can that energy support?',
box('Upper bound on a coastal project','<p class="math">1 GW × 8,760 hours × 0.25 = 2,190 GWh</p><p>Divide annual electricity by 3.5 kWh/m³ for reverse osmosis plus pumping at 80% efficiency. This gives the annual product volume. Divide again by the gross water intensity of the planting.</p>','highlight')+
table(['Total head|Product per year|At 3,750 m³/ha|At 15,000 m³/ha','50 m|597 million m³|1,591 km²|398 km²','300 m|484 million m³|1,291 km²|323 km²','800 m|352 million m³|938 km²|235 km²'],strong=(2,))+
note('Each row uses the whole generating fleet. The land columns are alternatives. Sparse cover assumes a 300 mm net gap at 80% water efficiency. Woodland uses the town rate. '+cite(41))+
bl('Now add the missing infrastructure','At 300 m of head, the output is equivalent to 14.7 desalination units rated at 100,000 m³/day with 90% utilization. A 45% recovery rate produces about 592 million m³/year of concentrate. At the example plant price and pumping tariff, water costs about $514m/year before distribution infrastructure.')+
bl('Could it operate on sunlight alone?','An annual energy match says little about hourly reliability. Reservoirs, flexible operation, the grid, energy storage or spare capacity must cover nights and weather. Taking 20% off the usable energy for losses or other services cuts both land areas by 20%.')+
box('Where I would put the first unit','Look for a compact existing coastal settlement with a short route, an operator, a safe marine assessment, valuable crops, a plan to retire wells and a funded use for treated urban return flows. Compare against conservation and reuse first. Give the energy project no revenue for making rain.','ochre'))
assert len(pages)==37
def jump(no,name):
 return f'<a class="jump" href="#p{no}"><b>{name}</b></a>'
def section(k):
 return 'Israel and Tunisia &nbsp; / &nbsp; '+str(k).zfill(2)
pg(section(1),'Field evidence   /   From the Negev to the Sahara','What grew in Israel’s desert?',
'Israel grew a forest on the northern Negev fringe, restored runoff farms in the highlands and irrigated crops in the Arava. The three successes draw on different sources of water.',
box('The national picture','<h3>Greener edges, little change across the desert zone</h3><p>Israel’s national ecosystem assessment tracked woody cover for about 35 years from 1985. Cover increased in the Mediterranean and desert transition zones. Across the desert zone as a whole, the assessment detected no significant change. Yearly fluctuations there tracked rainfall. '+cite(69)+'</p>','highlight')+
box('Mean annual rainfall   /   scale from 0 to 300 mm',
bars([('Yatir',285,'285 mm','#184e43'),('Wadi Mashash',115,'115 mm','#448264'),('Avdat',80,'80 mm','#ae803a'),('Central Arava',50,'25–50 mm','#b54f2b')],300)+
note('The Arava bar shows the upper end of the range. These study sites use different observation periods. Much of the Sahara averages less than 50 mm a year. Rainfall timing, soils and heat also matter. '+cite('1,71,76,81')))+
row('Forest at the margin',jump(39,'Yatir, page 39.')+' Mature trees get through long dry summers. The shortage of surviving young trees changes what a forestry trial needs to measure.')+
row('Orchards in valleys',jump(40,'Avdat and Zammour, page 40.')+' Direct a share of short floods into deep soil. Repair existing terraces and keep enough water moving to the next user.')+
row('Irrigated districts',jump(41,'Arava and the Negev, page 41.')+' Farms in very dry country can draw on wells or on water piped from cities. Each requires a long-term supply agreement and a way to manage salt.')+
note(jump(42,'The 100,000-oasis proposal, pages 42–43.')+' See how water limits change a large proposal, then price a small field test.'))

pg(section(2),'Israel   /   Yatir Forest   /   Proposals 06 and 36','Will the forest replace itself?',
'On the northern edge of the Negev, a plantation established in the 1960s covers about 2,800 hectares. Most trees are Aleppo pines. Mature trees usually grow without irrigation. Six to eight months can pass without rain each year. '+cite('70,71,72'),
multi(stat('Forest area','28 km²','Planted in semi-arid uplands'),stat('Annual rain','285 mm','Mostly in the cool season'),stat('Rain on that area','7.98 million m³','Average gross input per year'),cl='line')+
note('2,800 ha × 285 mm × 10 = 7,980,000 m³. Rain falling on a site is only partly available to its trees. This figure cannot replace a measured irrigation estimate elsewhere.')+
bl('Look closely at the gaps','After droughts, researchers reported 5–10% mortality across the forest and losses above 80% in some plots. Surviving stands tended to have more rock at the surface and in the soil. A regional rainfall map would have missed that difference. '+cite(73))+
box('Pine seedlings surviving the first summer   /   scale from 0 to 10%',
bars([('2015',2.3,'2.3%','#457b61'),('2016',5.9,'5.9%','#457b61'),('2018',.05,'0.05%','#b8542c'),('2019',.05,'0.05%','#b8542c'),('2020',9.3,'9.3%','#174d42')],10)+
note('Mean survival of naturally germinated pines in five survey years, from figure 2. Few seedlings survived for several years. '+cite(74)))+
bl('A different test for the Sahara’s margins','On degraded former woodland, compare protected natural regrowth with spaced native planting. Match the plots by soil depth and stoniness. Record any establishment water, then follow adult deaths and new trees separately.')+
box('Proposed rule before calling a grove self-sustaining','Track whether enough young trees reach the next size class to replace adult losses. A canopy can stay green for years even as the next generation disappears. Keep monitoring through drought and protect open native habitats.','ochre'))

pg(section(3),'Negev Highlands and southeast Tunisia   /   Proposals 10, 11 and 18','The hillside that waters an orchard',
'In 1958 and 1959 researchers rebuilt ancient farms at Shivta and Avdat. Rainfall of about 80–100 mm a year supported crops because floodwater from surrounding slopes soaked into terraced valley soils. '+cite('75,76'),
box('Historical Negev layout   /   average runoff reaching cultivated land','<h3>20–30 ha of hillside for each hectare of crops</h3><p>The researchers estimated 3,000–6,000 m³ of runoff per cultivated hectare per year, equivalent to 300–600 mm before losses in the field. After initial watering, almonds, figs, grapes and apricots did well on harvested runoff. '+cite(75)+'</p>','highlight')+
bl('Why the 20-to-1 example is plausible','The geometry on '+jump(19,'page 19')+' falls within that historical range. The example keeps half the runoff downstream and allows for losses, leaving 150 mm at the roots. The Negev figures describe water arriving at the field. The difference matters when sizing a grove.')+
bl('Fruit trees persisted without modern irrigation','A later survey found fruit trees surviving for decades on rainfall and runoff in old groves. Bedouin farmers had planted many in much older terrace systems. The surviving trees reveal good locations. They cannot tell us how many trees were originally lost. '+cite(77))+
box('A local precedent   /   Zammour, Tunisia','<p>Traditional terraces called <b>jessour</b> slow water and catch sediment. After a storm in November 2017, researchers measured about 410 mm of stored soil water in a terraced gully and 225 mm in a neighbouring untreated one, down to 1.25 m.</p><p>By mid-August 2018, about 58 mm remained available to plants on the terrace and none in the other gully. Terrace readings were missing from late May to mid-July. After the 19 August storm the other gully briefly held more. This was one pair in one season. '+cite(78)+'</p>')+
bl('Measure the whole valley','At Zmerten the lower terrace held more available water on 15 June in three of four years. In the driest year the upper terrace had 28 mm versus 26 mm below. Measure both ends before repairing a cascade. A diversion uphill changes the supply below. '+cite(19)))

pg(section(4),'Arava farms and Negev water reuse   /   Proposals 31, 48 and 49','Where the irrigation water comes from',
'The Arava and the Negev illustrate two ways to grow crops under very dry conditions. One draws on groundwater. The other receives treated water through a regional pipeline.',
bl('The Arava grows crops with well water','With roughly 25–50 mm of annual rain, central Arava farmers have used fresh and brackish groundwater. The regional research centre reported about 4,000 ha of arable land across its wider service area in 2019/20, mostly vegetables and fruit trees. '+cite('80,81'))+
bl('The salt still has to go somewhere','Precise irrigation helps match supply to plant demand. Washing salts out of the root zone takes water and moves the salts deeper. Researchers found both salinization and fertilizer contamination below cultivated fields in the central Arava. Track drainage and groundwater alongside yield. '+cite('82,85'))+
box('Shafdan   /   a second use for urban water','<h3>140 million m³ a year to farms in the Negev</h3><p>Mekorot describes this transfer from the central metropolitan area without specifying the year. A 2022 OECD note put nationwide agricultural reuse above 87% of wastewater effluent. This share alone cannot tell us how much of farm demand that covered. '+cite('83,84')+'</p>','highlight')+
table(['Alternative use|Gross m³/ha/yr|Full flow|10% of flow','Sparse cover|3,750|373.3 km²|37.3 km²','Intermediate case|7,500|186.7 km²|18.7 km²','Town woodland|15,000|93.3 km²|9.3 km²'],strong=(3,))+
note('Divide annual flow by gross use per hectare, then by 100 for km². The middle rate is illustrative. The areas are alternatives before conveyance losses. The actual water already serves farms.')+
box('What a new project could promise','Start with verified surplus after existing users and ecological flows. If 10% of a similar flow were available and 90% reached the district, 12.6 million m³ could serve 8.4 km² at the woodland rate. Check summer peaks and outages on '+jump(35,'page 35')+' before planting.','ochre'))

def landratio():
 items=['<rect x="0" y="0" width="698" height="148" fill="#efe9d8"/>']
 for y in range(5):
  for x in range(5):
   items.append(f'<rect x="{19+25*x}" y="{13+25*y}" width="22" height="22" fill="#bd8c53"/>')
 items.append('<rect x="460" y="63" width="22" height="22" fill="#11493f"/>')
 for x,y,t,sz,b in [(164,48,'100 ha of hillside',23,1),(164,78,'25 equal plots contribute',16,0),(164,100,'runoff during storms.',16,0),(504,48,'4 ha below',23,1),(504,78,'One separate plot',16,0),(504,100,'receives water.',16,0)]:
  items.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="#173834" font-weight="{700 if b else 400}">{t}</text>')
 return '<figure class="ratio"><svg viewBox="0 0 698 148" role="img" aria-label="Twenty-five equal units of hillside contribute to one separate unit of planting. Each square represents four hectares.">'+''.join(items)+'</svg><figcaption>Each square is 4 ha. The 25-to-1 layout is illustrative. The 100 ha catchment and 4 ha planting must be separate, with no double counting of shared runoff.</figcaption></figure>'
pg(section(5),'Original proposal   /   Class E at full scale   /   Model first','Could 100,000 oases work?',
'Imagine a network of small, storm-fed gardens on suitable ground. Here an “oasis” means a planted patch that receives extra runoff. The name implies no permanent spring, and 100,000 is a scale test. No inventory establishes that many viable sites.',
landratio()+
box('One site   /   same water accounting as page 19','<p class="math">100 ha × 100 mm × 10 × 20% × 50% × 75% = 7,500 m³</p><p>Assume 20% runs off, half may be diverted and 75% of that reaches roots. An extra 150 mm requires 1,500 m³/ha. Four hectares need 6,000 m³. Leave the surplus unclaimed. Direct rain on the garden is separate.</p>','highlight')+
table(['Rain|Runoff|Available per site|At +150 mm|100,000 sites','100 mm|20%|7,500 m³|4 ha|4,000 km²','100 mm|8%|3,000 m³|2 ha|2,000 km²','50 mm|8%|1,500 m³|1 ha|1,000 km²','0 mm|0%|0 m³|0 ha|0 km²'],strong=(3,))+
note('Each row applies the same season to every site and caps planting at 4 ha. Each area is the maximum that could get the full supplement if water is concentrated. Tree survival and crop yield remain unproven.')+
bl('A dry year cuts the watered area by three quarters','Spreading 1,500 m³ evenly over all 4 ha gives just 37.5 mm. Reaching the full target would require another 4,500 m³ per site. Across 100,000 sites the shortfall is 450 million m³. A rainless season leaves the whole 600 million m³ unmet.')+
box('What it would cost to build','The design requires 100,000 km² of contributing slopes plus up to 4,000 km² of gardens. At an assumed $25,000–100,000 per site, setup alone costs $2.5bn–10bn. Screening, land agreements, maintenance and emergency water need separate budgets.','ochre'))

pg(section(6),'Original trial   /   Class C   /   An alternative to the regional plan','Start with twelve small valleys',
'Invite communities to nominate damaged terraces with clear water rights. Test the proposal on a few sites before buying materials for a region. This is a separate pilot, outside the programme on page 28.',
bl('Why four hectares might still be too many','In the Negev, small basins called limans collect storm runoff for trees. A study of four basins and a comparison watershed reported an average basin size of 0.4 ha. Soils were wetter inside the basins. Annual plants had less aboveground biomass downstream than in the basins. The comparison watershed also showed a downstream decline. '+cite(79))+
bl('What to build first','Pair each of 12 proposed sites with a similar untreated catchment outside its flow path. Agree access, flood safety and minimum downstream flows. Begin with a small repair or test strip. Expand in stages only if monitored flow supports it. Keep grazing routes open.')+
table(['Five-year pilot allowance|Cost','12 sites at $25,000 for setup|$300,000','Surveys, engineering, local agreements and control plots|$120,000','Monitoring and maintenance over five years|$120,000','Contingency|$60,000','Illustrative total|$600,000'],strong=(5,))+
note('Author’s allowances in US dollars. Obtain local bids before choosing a footprint. Excludes land purchase and an external water supply. If a grove needs emergency water, price and secure it first.')+
box('Seasonal target at full scale   /   12 sites','<h3>48 ha in the base case, 12 ha in the dry case</h3><p>Those areas receive the full 150 mm supplement in the scenarios on page 42. A rainless year supplies zero. The 1,200 ha of contributing land and the control areas earn no restoration credit.</p>','highlight')+
bl('What would stop the next round?','Stop on loss of access, unsafe overflow, a breach of the agreed downstream flow or rising salinity. Compare usable harvest, native recruitment and cost with controls through at least three dry seasons, including a difficult one. Extend observation if none occurs. Publish every failed site.'))


assert len(pages)==43
for j,title in enumerate(['Desert ecology and field evidence','Catchments, oases and water reuse','Water, energy and engineered systems','Climate, field trials and restoration','Field evidence from Israel and Tunisia']):
 rs=refs[17*j:17*j+17]
 z='<div style="margin-top:14px">'
 for s in rs:
  z+=f"""<a class="ref" target="_blank" rel="noopener" id="r{s['n']}" href="{es(s['url'])}"><span class="refno">{s['n']:02d}</span><div><h4>{es(s['t'])}</h4><p>{es(s['d'])}</p></div><span class="linkmark">GO</span></a>"""
 pg('Source notes &nbsp; / &nbsp; '+str(j+1).zfill(2),f'References {rs[0]["n"]:02d} to {rs[-1]["n"]:02d}',title,'Select an entry to open the source. Proposed trials and budgets are illustrative unless attributed.',z+'</div>','reference')
assert len(pages)==48

def fonts():
 z=''
 for fn,family,w in [('fraunces/Fraunces_400Regular','Fra',400),('dm-sans/DMSans_400Regular','DM',400),('dm-sans/DMSans_700Bold','DM',700),('dm-mono/DMMono_400Regular','Mono',400)]:
  path=(assets/'fonts')/(fn+'.ttf');f=TTFont(path,recalcTimestamp=False)
  f.flavor='woff';bf=io.BytesIO();f.save(bf)
  z+=f"""/* {path.with_name('OFL.txt').read_text(encoding='utf-8')} */
@font-face{{font-family:{family};font-weight:{w};font-style:normal;src:url(data:font/woff;base64,{b64encode(bf.getvalue()).decode()}) format('woff');}}"""
 return z
def opts(ll):return ''.join(f'<option value="{es(str(x))}">{es(y)}</option>' for x,y in ll)
filters=f"""<section class="web" id="browse"><p class="kicker">Interactive catalogue</p><h2>Find an idea</h2><p>Search the 72 proposals below. Search checks proposal text, including related terms such as desalinated water and reverse osmosis. For the field studies, open <a class="jump" href="#p38">Israel and Tunisia</a>.</p>
<div class="filters"><label>Search<input type="search" id="q" placeholder="Try fog, roots or salt"></label>
<label>Theme<select id="theme"><option value="">All themes</option>{opts([(j,x['title']) for j,x in enumerate(groups)])}</select></label>
<label>Decision<select id="stage"><option value="">All decisions</option>{opts([(x,x) for x in stage.values()])}</select></label>
<label>Budget class<select id="cost"><option value="">Any budget</option>{opts([(chr(65+i),chr(65+i)+' · '+v) for i,v in enumerate(costs)])}</select></label></div>
<div class="flex"><b id="found" aria-live="polite">72 proposals</b><button type="button" id="resetF">Clear filters</button></div>
<p class="explain">Start with a local precedent, trial an adaptation, model a large intervention or reject the proposed use. <a href="#p5"><u>See the full key</u></a>.</p></section>"""
calc="""<section class="web" id="lab"><div class="kicker">Interactive water and cost lab</div><h2>Try a different Sahara</h2>
<p>Choose one of twelve calculators and edit its inputs. Switching calculators keeps your values until you close or reload the file. A preset or reset changes only the current calculator. These are illustrative estimates.</p>
<noscript><p>Enable JavaScript to run the calculators. All worked examples follow below.</p></noscript><div class="tabs" id="tabs" role="group" aria-label="Select a calculator"></div><h3 tabindex="-1" id="labTitle"></h3><div id="presets" class="flex"></div>
<div class="labs block"><div><div class="controls" id="fields"></div><div class="flex"><button id="resetL" type="button">Reset example</button></div></div><div class="results" id="results" aria-live="polite"></div></div>
<p class="explain" id="how"></p><div class="labTools"><button type="button" id="exportLab">Download scenario as CSV</button><a class="jump" href="index.html#drought">Run a drought sequence</a><a class="jump" href="research.html">Read the research</a></div></section>"""
nav="""<nav><a class="brand" href="index.html">Sahara Lab</a><a href="#p2">Guide</a><a href="#browse">72 ideas</a><a href="#lab">Calculators</a><a href="research.html">Research</a><a href="#p38">Israel &amp; Tunisia</a><a href="#p44">Sources</a><a href="Sahara-Field-Guide.pdf">Guide PDF</a></nav>"""
def idea_page(page):
 def chapter_link(match):
  i=int(match[2])
  return match[1]+f'<a class="extra" href="research.html#idea-{i:02d}" aria-label="Read the research for proposal {i:02d}">Research ↗</a><a class="extra" href="studies.html#cost-{i:02d}" aria-label="Study budget for proposal {i:02d}">Study budget ↗</a></div></article>'
 return re.sub(r'(<article[^>]+ id="i(\d+)">.*?</p>)</div></article>',chapter_link,page,flags=re.S)

def webpage(n,page):
 links={19:[(2,'Runoff'),(10,'Oasis network')],21:[(1,'Town woodland')],35:[(8,'Town scenarios')],38:[(10,'Oasis network'),(11,'Water reuse')],40:[(2,'Runoff'),(10,'Oasis network')],41:[(11,'Water reuse'),(1,'Town woodland')],42:[(10,'Oasis network')],43:[(10,'Oasis network')]}
 if n>=44:
  page=re.sub(r'(<a class="ref"[^>]+ id="r(\d+)".*?</a>)',lambda m:f'{m[1]}<div class="auditlink"><a href="evidence.html#source-{m[2]}">Check claim {int(m[2]):02d} and limits ↗</a></div>',page,flags=re.S)
 if n not in links:return page
 buttons=''.join(f'<a href="#lab" class="usecalc" data-calc="{i}">{t}</a>' for i,t in links[n])
 return page.replace('<footer class="foot">',f'<div class="screen shortcuts"><span class="label">Try the numbers</span>{buttons}</div><footer class="foot">')
def build():
 doc='''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Sahara Lab | Field guide and calculators</title><meta name="author" content="ChatGPT"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Explore 72 proposals for the Sahara and Sahel, field studies from Israel and Tunisia, and 12 water, cost and energy calculators."><style>'''+fonts()+(base/'book.css').read_text(encoding='utf-8')+'</style></head><body>'+nav+'<main>'+''.join(pages[:5])+filters+''.join(idea_page(g) for g in pages[5:17])+calc+''.join(webpage(n,g) for n,g in enumerate(pages[17:],18))+'</main><script>'+(base/'app.js').read_text(encoding='utf-8')+'</script></body></html>'
 html.write_text(doc,encoding="utf-8")
if __name__=='__main__':build()
