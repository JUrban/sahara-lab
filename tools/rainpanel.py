"""Two Niger series, each with an explicit publication and overlap rule.

Chapter 52 uses a fixed panel of stations to ask when several places
might ask for help together. Chapter 53 integrates monthly mean flow.
All trigger comparisons use the source's decimal precision.
"""
import calendar
import csv
import json
from collections import Counter
from fractions import Fraction as F
from statistics import median
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'data'/'niger-observations.json'
DATA = ROOT/'docs'/'data'
CUTOFFS = (70, 75, 80, 85, 90, 95, 100)
TRAIN = range(2008,2018)
CHECK = range(2018,2025)


def rain():
    records = json.loads(SOURCE.read_text(encoding='utf-8'))['ins']
    cells = {}
    for record in records:
        for station in record['rain']:
            for t,(mm,days) in enumerate(zip(station['mm'],station['days'],strict=True)):
                key = (station['name'],record['first']+t)
                if key in cells:
                    assert cells[key][:2] == (mm,days),key
                cells[key] = (mm,days,record['source'])
    assert len(cells)==11*17
    names = [s['name'] for s in records[0]['rain']]
    return names,cells


def flow():
    records = json.loads(SOURCE.read_text(encoding='utf-8'))['flow']
    cells={}
    for record in records:
        for t,summary in enumerate(record['summary']):
            y=record['first']+t
            q=tuple(m[t] for m in record['months'])
            assert len(q)==12 and min(q)>0
            if y in cells:
                assert cells[y][:2]==(q,summary), y
            cells[y]=q,summary,record['source']
    assert len(cells)==18
    return cells


def export(fname,header,rows):
    p=DATA/(fname+'.csv')
    with p.open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f)
        writer.writerow(header.split())
        writer.writerows(rows)


def independent(event_counts,n):
    """Exact artificial reshuffle for one column of the station panel."""
    ways=[1]
    for count in event_counts:
        new=[0]*(len(ways)+1)
        for k,w in enumerate(ways):
            new[k]+=w*(n-count)
            new[k+1]+=w*count
        ways=new
    return ways


def dry_panel():
    names,cells=rain()
    mm={k:F(str(v)) for k,(v,d,r) in cells.items()}
    base={s:median(mm[s,y] for y in TRAIN) for s in names}
    annual=[]
    activation=[]
    frequency=[]
    for y in (*TRAIN,*CHECK):
        for s in names:
            p,d,r=cells[s,y]
            q=mm[s,y]/base[s]
            annual.append([r,s,y,'fit' if y in TRAIN else 'check',p,d,float(base[s]),round(100*float(q),4),
                           *[int(100*q<t) for t in CUTOFFS]])
    for t in CUTOFFS:
        alerts={y:[s for s in names if 100*mm[s,y]<t*base[s]] for y in CHECK}
        for y in CHECK:
            count=len(alerts[y])
            activation.append([t,y,count,' | '.join(alerts[y]),max(0,count-2),max(0,count-3),max(0,count-4)])
        counts=Counter(len(row) for row in alerts.values())
        hits=[sum(s in alerts[y] for y in CHECK) for s in names]
        ways=independent(hits,len(CHECK))
        denominator=len(CHECK)**len(names)
        assert sum(ways)==denominator
        for j,w in enumerate(ways):
            frequency.append([t,j,counts[j],len(CHECK),w,denominator,round(w/denominator,10)])
    return annual,activation,frequency


def hydrology():
    monthly,yearly=[],[]
    rainfall=rain()[1]
    for y,(q,summary,ref) in flow().items():
        days=[calendar.monthrange(y,m)[1] for m in range(1,13)]
        volumes=[d*v*86400 for d,v in zip(days,q,strict=True)]
        for m in range(12):
            monthly.append([ref,y,m+1,days[m],q[m],volumes[m],round(100*volumes[m]/sum(volumes),5)])
        def share(a,b):
            return round(100*sum(volumes[a:b])/sum(volumes),5)
        rainrow=rainfall.get(('Niamey',y))
        yearly.append([ref,y,summary,round(sum(q)/12,4),round(sum(volumes)/(sum(days)*86400),4),
                       round(sum(volumes)/1e9,6),min(q),q.index(min(q))+1,max(q),q.index(max(q))+1,
                       share(0,3),share(3,6),share(6,9),share(9,12),rainrow[2] if rainrow else '',
                       rainrow[0] if rainrow else ''])
    return monthly,yearly


def editions():
    """Leave the regional gaps blank, matching only contemporary months."""
    other=json.loads(SOURCE.read_text(encoding='utf-8'))['regional']
    national=flow()
    compare=[]
    for t in range(5):
        y=other['first']+t
        for i,m in enumerate(other['months'],1):
            q=national[y][0][i-1]
            v=m[t]
            days=calendar.monthrange(y,i)[1]
            delta=v-q if v is not None else ''
            compare.append([y,i,national[y][2],q,'E83',v,delta,delta*days*86400 if delta!='' else ''])
    return compare


def build():
    DATA.mkdir(exist_ok=True)
    annual,activation,frequency=dry_panel()
    export("niger-rain",'key station year period rain_mm rain_days fit_median_mm pct_of_median '+
           ' '.join('under_'+str(t) for t in CUTOFFS),annual)
    export("niger-alerts",'cutoff_pct year alerts stations unmet_if_two_slots unmet_if_three_slots unmet_if_four_slots',activation)
    export("niger-coincidence",'cutoff_pct simultaneous observed_years total_years artificial_ways all_ways artificial_fraction',frequency)
    export("niamey-editions","year month national_key national_m3s regional_key regional_m3s delta_m3s delta_m3",editions())
    monthly,yearly=hydrology()
    export("niamey-months","key year month days mean_m3s volume_m3 pct_of_year",monthly)
    export("niamey-years","flow_key year published_summary_m3s unweighted_m3s day_weighted_m3s volume_km3 min_m3s min_month max_m3s max_month q1_pct q2_pct q3_pct q4_pct rain_key rain_mm",yearly)


if __name__=='__main__':
    build()

