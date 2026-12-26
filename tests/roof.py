"""Independent checks on the roof experiment and cited table subtotals."""
import csv
from itertools import product
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'docs/data'
places={r['id']:r for r in json.loads((ROOT/'data/stations.json').read_text(encoding="utf-8"))['stations']}


def read(name):
    with (DATA/('roof-'+name+'.csv')).open(newline='',encoding='utf-8') as f:
        return list(csv.DictReader(f))


def totals(r):
    p=places[r['station']]['normal_p_mm']
    inputs=[round(750*rain) for rain in p]
    hot={'flat':[], 'summer':[6,7,8,9], 'winter':[11,12,1,2]}[r['profile']]
    targets=[10000 if not hot else 20000 if m in hot else 5000 for m in range(1,13)]
    return inputs,targets


def minimum(events):
    # Biggest running fall from an earlier high in two repetitions. No storage code shared.
    peak=level=need=0
    for x in events+events:
        level+=x
        if level>peak:
            peak=level
        elif peak-level>need:
            need=peak-level
    return need


def backward(q,d):
    # Independent direct interval check for simultaneous netted events.
    return max([0]+[sum(d[i%12]-q[i%12] for i in range(m,m+n))
                    for m in range(12) for n in range(1,13)])


limits=read('limits')
assert len(limits)==153
count=0
thresholds={}
for r in limits:
    q,d=totals(r)
    assert sum(q)==float(r['annual_supply_l'])*10
    assert max(0,sum(d)-sum(q))==float(r['annual_gap_l'])*10
    if sum(d)>sum(q):
        assert all(r[k]=='' for k in r if k.endswith('_min_l'))
        continue
    assert float(r['net_min_l'])*10==backward(q,d)
    highest=0
    for order in product([0,1],repeat=12):
        stream=[]
        for i,x in enumerate(order):
            stream.extend((-d[i],q[i]) if x else (q[i],-d[i]))
        v=minimum(stream)
        if not any(order):
            assert v==float(r['rain_first_min_l'])*10
        if all(order):
            assert v==float(r['demand_first_min_l'])*10
        highest=max(v,highest)
        count+=1
    assert highest==float(r['mixed_max_min_l'])*10
    thresholds[r['station'],r['profile']]=r
assert count==307200
for k,value in zip(['flat','summer','winter'],[(14,11,11,9),(16,12,7,5),(12,11,10,10)]):
    group=[r for (code,reg),r in thresholds.items() if reg==k and not r['review']]
    assert len(group)==24
    assert tuple(sum(float(r[m+'_min_l'])<=5000 for r in group)
                 for m in ('net','rain_first','demand_first','mixed_max'))==value


def check(rows):
    for i,r in enumerate(rows):
        assert int(r['month'])==i+1
        if i:
            assert r['opening_l']==rows[i-1]['end_l']
        q,d=totals(r)
        assert q[i]==10*float(r['received_l']) and d[i]==10*float(r['demand_l'])
        v={k:float(v) for k,v in r.items() if k.endswith('_l')}
        assert 0<=v['end_l']<=v['capacity_l']
        assert v['opening_l']+v['received_l']==v['spill_l']+v['used_l']+v['end_l']
        assert v['used_l']+v['short_l']==v['demand_l']
    assert rows[0]['opening_l']==(rows[-1]['end_l'] if rows[0]['opening_mode']=='periodic' else '0.0')


months=read('months')
assert len(months)==648
for i in range(0,len(months),12):
    check(months[i:i+12])
cases=read('service')
assert len(cases)==2295
for r in cases:
    q,d=totals(r)
    cap=round(float(r['capacity_l'])*10)
    opening=round(float(r['opening_l'])*10)
    total=met=0
    store=opening
    for amount,want in zip(q,d):
        if r['order']=='demand_first':
            asked=min(want,store)
            store=min(cap,store-asked+amount)
        else:
            store+=amount
            if r['order']=='rain_first':
                store=min(cap,store)
            asked=min(want,store)
            store=min(cap,store-asked)
        met+=int(asked==want)
        total+=asked
    assert opening==store and total==float(r['service_l'])*10
    assert sum(q)-total==float(r['annual_spill_l'])*10
    assert sum(d)-total==float(r['annual_shortfall_l'])*10 and met==int(r['months_fully_served'])
    t=thresholds.get((r['station'],r['profile']))
    assert (met==12)==(bool(t) and cap>=float(t[r['order']+'_min_l'])*10)

# Bedoui & Känzig, 2024, tables 8 through 10. Final cost columns, in printed order.
assert 50000/(100*.8)==625 and 526*100*.8==42080
assert sum([2220,792,11305,2970,10,48,300,76,1200,1950,455,250,230,250,40,525,43,70,50,35,130])==22949
assert 22949+180+1600+600+700==26029 and 26379-26029==350
assert sum([350,280,150,6,2.5,2.5,5,50])==846
print(f'Roof limits, {count:,} event sequences, service cases, monthly balances and Tunisian subtotals passed.')

