"""Independent recalculation from the numeric tables with no project imports."""
import csv
import datetime as dt
import json
import statistics
from fractions import Fraction
from pathlib import Path

base=Path(__file__).resolve().parents[1]
def csv_rows(filename):
    with (base/'docs/data'/(filename+'.csv')).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))


raw=json.loads((base/'data/niger-observations.json').read_text(encoding='utf-8'))
rain=csv_rows('niger-rain')
assert len(rain)==187
original={}
for panel in raw['ins']:
    for s in panel['rain']:
        for j in range(5):
            key=s['name'],panel['first']+j
            value=s['mm'][j],s['days'][j]
            assert original.setdefault(key,value)==value
assert len(original)==11*17
stations={s for s,_ in original}
for r in rain:
    key=r['station'],int(r['year'])
    assert original[key]==(float(r['rain_mm']),int(r['rain_days']))
    assert r['period']==('fit' if key[1]<=2017 else 'check')
    values=sorted(round(v[0]*10) for (s,y),v in original.items() if s==key[0] and y<2018)
    twice=values[4]+values[5]
    assert twice==round(20*float(r['fit_median_mm']))
    assert abs(float(r['pct_of_median'])-100*round(20*original[key][0])/twice)<.000051
    for cut in range(70,101,5):
        assert int(r['under_'+str(cut)])==int(100*round(20*original[key][0])<cut*twice)
assert sum(int(r['under_80']) for r in rain if r['period']=='check')==9

calls=csv_rows('niger-alerts')
histogram=csv_rows('niger-coincidence')
assert len(calls)==49 and len(histogram)==84
for cut in range(70,101,5):
    test=[r for r in rain if r['period']=='check' and int(r['under_'+str(cut)])]
    draws=[r for r in calls if int(r['cutoff_pct'])==cut]
    assert len(draws)==7
    for r in draws:
        hit=[q['station'] for q in test if q['year']==r['year']]
        assert len(hit)==int(r['alerts'])
        assert sorted(hit)==sorted(filter(None,r['stations'].split(' | ')))
        for n,word in enumerate(('two','three','four'),2):
            assert int(r['unmet_if_'+word+'_slots'])==max(len(hit)-n,0)
    freq=[r for r in histogram if int(r['cutoff_pct'])==cut]
    assert [int(r['simultaneous']) for r in freq]==list(range(12))
    assert [int(r['observed_years']) for r in freq]==[sum(int(r['alerts'])==k for r in draws) for k in range(12)]
    # Evaluate at 12 points to identify the entire degree-11 polynomial.
    for x in range(-5,7):
        product=1
        for s in stations:
            count=sum(t['station']==s for t in test)
            product*=x*count+7-count
        assert product==sum(int(row['artificial_ways'])*x**k for k,row in enumerate(freq))
    assert sum(int(r['artificial_ways']) for r in freq)==7**11
    for v in freq:
        assert abs(float(v['artificial_fraction'])-int(v['artificial_ways'])/7**11)<.000000000051
    if cut==80:
        assert Fraction(int(freq[4]['artificial_ways']),7**11)==Fraction(16,2401)
        assert [int(r['alerts']) for r in draws]==[1,1,0,4,1,2,0]

monthly=csv_rows('niamey-months')
years=csv_rows('niamey-years')
flow={}
for table in raw['flow']:
    for m,seq in enumerate(table['months'],1):
        for j,v in enumerate(seq):
            assert flow.setdefault((table['first']+j,m),v)==v
assert len(monthly)==len(flow)==216 and len(years)==18
for r in monthly:
    y,m=int(r['year']),int(r['month'])
    assert int(r['mean_m3s'])==flow[y,m]
    end=dt.date(y+(m==12),m%12+1,1)
    duration=end-dt.date(y,m,1)
    assert int(r['days'])==duration.days
    assert int(r['volume_m3'])==duration.total_seconds()*flow[y,m]
for r in years:
    ym=[q for q in monthly if q['year']==r['year']]
    total=sum(int(q['volume_m3']) for q in ym)
    days=sum(int(q['days']) for q in ym)
    assert abs(float(r['volume_km3'])*1e9-total)<=501
    assert abs(float(r['day_weighted_m3s'])-total/(days*86400))<=.000051
    for j in range(4):
        pct=100*sum(int(q['volume_m3']) for q in ym[3*j:3*j+3])/total
        assert abs(float(r[f'q{j+1}_pct'])-pct)<.000006
    for fn,key in ((min,'min'),(max,'max')):
        k=fn(ym,key=lambda q:int(q['mean_m3s']))
        assert r[key+'_m3s']==k['mean_m3s'] and r[key+'_month']==k['month']
assert years[-1]['rain_mm']=='' and years[-2]['rain_mm']=='676.4'
assert round(statistics.correlation([float(y['rain_mm']) for y in years[:-1]],
                                    [int(y['min_m3s']) for y in years[:-1]]),3)==.091
overlap=csv_rows('niamey-editions')
assert len(overlap)==60
assert {(r['year'],r['month']) for r in overlap if not r['regional_m3s']}=={('2020','7'),('2022','12')}
assert sum(int(r['delta_m3s'])>0 for r in overlap if r['delta_m3s'])==56
assert sum(int(r['delta_m3']) for r in overlap if r['year']=='2018')==4421692800
print('Recomputed 187 station-years, seven trigger thresholds, 216 discharge months and the regional comparison.')
