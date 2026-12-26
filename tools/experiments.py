"""Reproducible experiments in Chapters 56 and 73–78. No network or personal data."""
import csv
from itertools import product, combinations
from fractions import Fraction
from shutil import copyfile
from economics import save_csv
from manuscript import DOCS, ROOT

OUT = DOCS / 'data'
ROUTES = [
 ('Regrowth on farms',[2,1,7]),('Valley flood sharing',[15,13,14]),
 ('Living refuges',[19,22,24]),('Oasis repair',[26,28,25]),
 ('Urban shade',[32,31,36]),('Atmospheric water',[37,39,38]),
 ('Nursery methods',[56,55,58]),('Large interventions',[66,61,71])]
GRID = [[5,15,25,40.5],[5,10,20,50],['PST','ST','T'],[100,75],[7500,15000,22500],[100,150],[100,50]]

def cells():
    with (ROOT/'data/egypt.csv').open(encoding='utf-8') as f:
        return [[int(t),p,g,round(float(v)*10),int(n)] for t,p,g,v,n in list(csv.reader(f))[1:]]

def bounds(table,area,share,grade,delivery,rate,peak,flow):
    # v is in units of 100,000 m³. Percentages are integer points.
    capacity = Fraction(int(2*area)*rate*peak*10000,2*share*delivery*flow)
    lo=hi=0
    for _,_,g,v,n in table:
        if g not in grade: continue
        slots = v*100000 // capacity
        lo += int(slots >= n)
        hi += min(n,slots)
    return dict(ha=area,available_pct=share,grades=grade,delivery_pct=delivery,
                gross_m3_ha=rate,peak_pct=peak,dry_flow_pct=flow,threshold_m3=float(capacity),
                lower=lo,upper=hi)

def avdat():
    with (ROOT/'data/avdat.csv').open(encoding='utf-8') as f:
        data=list(csv.DictReader(f))
    for j in (0,1):
        for i,r in enumerate(data):
            key=['runoff_mm_1965_66','runoff_mm_1966_67'][j]
            y=float(r[key]); base=float(data[i%4][key]);rain=[90.7,69.3][j]
            yield dict(surface=r['surface'],slope_pct=r['slope_pct'],season=['1965/66','1966/67'][j],
                       rain_mm=rain,runoff_mm=y,share_pct=100*y/rain,extra_mm=y-base,
                       change_pct=100*(y/base-1))

def power():
    for gain,q,kwh,factor,retained in product([11,12.64],[1000,2500,5000,7500,10000],
                        [1,2,4],[0,.05,.1,.2,.3,.4,.5,.6,.8],[.25,.5,1]):
        electricity=q*kwh
        yield dict(gross_t=gain,added_m3=q,kwh_m3=kwh,marginal_kg_kwh=factor,
                   retained_share=retained,electricity_kwh=electricity,alternative_t=electricity*factor/1000,
                   difference_t=gain*retained-electricity*factor/1000,
                   threshold_kg_kwh=gain*retained*1000/electricity)

def gum():
    for roots,output,price,days,cost in product([100,200,400],[.05,.10,.20],[350,470,600,800,1000],
                                              [45,90],[0,300]):
        capacity=days/1.45
        kg=min(capacity,roots*output)
        yield dict(bearing_trees=roots,kg_per_tree=output,cfa_kg=price,days_available=days,
                   cfa_day=cost,sold_kg=kg,days_used=kg*1.45,sales_cfa=kg*price,
                   margin_before_other_costs_cfa=kg*(price-1.45*cost))

def build(book):
    OUT.mkdir(exist_ok=True,parents=True)
    table=cells()
    for name in ['egypt','avdat']:
        copyfile(ROOT/('data/'+name+'.csv'),OUT/(name+'.csv'))
    save_csv(OUT/'water-bounds.csv',(bounds(table,*row) for row in product(*GRID)))
    save_csv(OUT/'avdat-comparison.csv',avdat())
    save_csv(OUT/'power.csv',power())
    save_csv(OUT/'gum.csv',gum())
    routes=[dict(code=chr(65+i),title=t,studies=' '.join(f'{k:02}' for k in ids),
                 total_usd=sum(book.studies[f'{k:02}'].total for k in ids)) for i,(t,ids) in enumerate(ROUTES)]
    save_csv(OUT/'packages.csv',routes)
    save_csv(OUT/'portfolios.csv',(
        dict(packages=' '.join(x['code'] for x in row),base_usd=sum(x['total_usd'] for x in row),
             high_usd=sum(x['total_usd'] for x in row)*1.2) for i in range(1,9) for row in combinations(routes,i)))
    save_csv(OUT/'shade.csv',(dict(extra_minutes=n,after_pct=195000/(4000+n),
             paired_difference_pp=195000/(4000+n)-37.5) for n in (0,500,1000,1200,2000)))

