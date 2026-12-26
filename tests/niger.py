"""Check printed FCFA, USD crosswalk and alternative five-year schedules independently."""
from pathlib import Path
from collections import Counter, defaultdict
import csv
import math

root=Path(__file__).resolve().parents[1]/'docs/data'


def read(key):
    with (root/('niger-'+key+'.csv')).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))


entries=read('items')
assert len(entries)==80
groups=defaultdict(list)
for r in entries:
    groups[r['technical_sheet']].append(r)
assert len(groups)==8
totals={'1.5':273800,'1.7':399200,'1.4':255800,'1.11':212700,'1.12':245800,'1.13':336500,'1.15':355400,'2.1':564720}
key={'1.5':400,'1.7':100,'1.4':300,'1.15':200}
assert sum(totals[k]*q for k,q in key.items())==297260000
for k,v in totals.items():
    rows=groups[k]
    assert sum(int(r['fcfa_per_ha']) for r in rows)==v
    assert all(int(r['package_fcfa_ha'])==v and int(r['package_usd_ha'])==round(v/611.6) for r in rows)
    assert math.isclose(sum(float(r['item_share_percent']) for r in rows),100,abs_tol=1e-6)
assert sum(int(r['item_fcfa_for_area']) for r in entries if r['item'] in ('replacement','guarding'))==21400000
cases=read('renewal')
assert len(cases)==72
count=Counter()
for r in cases:
    gap,days,manure,care=map(int,list(r.values())[:4])
    renew=45000/273800*448*400
    pit=418*300*(2000*days+45000*manure/100)/255800
    other=486100*care/100
    work=(pit+other)*4+renew*(4//gap)
    assert abs(work-float(r['four_year_work_usd']))<1e-6
    assert abs(sum(float(r[f'year_{yr}_work_usd']) for yr in range(2,6))-work)<1e-6
    total=work+716100
    assert abs(total-float(r['scheduled_total_usd']))<1e-6
    assert abs(1_000_000-total-float(r['headroom_usd']))<1e-6
    assert r['fits_one_million']==str(total<=1e6)
    if total<=1e6:
        count['fit']+=1
        count[manure]+=1
    if total<=949428:
        count['reserve']+=1
    if pit+other+renew<=58332:
        count['year']+=1
assert count=={'fit':12,0:7,50:4,100:1,'reserve':5,'year':2}
worst=max(float(r['scheduled_total_usd']) for r in cases)
assert round(worst)==1547659
assert [round((worst-230000)/2*m+230000) for m in (1,1.1,1.2)]==[888829,954712,1020595]
print('Investment tables, 80 entries, 72 alternative schedules and the 800 ha initial scope passed.')

