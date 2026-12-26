"""Use explicit intervals and daily calendars as independent checks on the replay."""
import calendar
import collections
import csv
import itertools
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import replay


def rows(s):
    with (ROOT/'docs/data'/('replay-'+s+'.csv')).open(newline='',encoding='utf-8') as f:
        return list(csv.DictReader(f))


# Count daily strings without using any of the bound calculations.
sizes=(2,3,4,3)
possibilities=collections.defaultdict(list)
for ticks in itertools.product('01',repeat=sum(sizes)):
    counts=tuple(ticks[sum(sizes[:i]):sum(sizes[:i+1])].count('1') for i in range(len(sizes)))
    run=max(map(len,''.join(ticks).split('1')))
    possibilities[counts].append(run)
assert len(possibilities)==240
for counts,gaps in possibilities.items():
    example=[[0,0,0,w,k] for w,k in zip(counts,sizes)]
    assert replay.dry_bounds(example)==(min(gaps),max(gaps))

source=json.loads((ROOT/'data/niger-rain-months.json').read_text(encoding='utf-8'))
data,annual={},{}
for entry in source['records']:
    for m,(p,w) in enumerate(zip(entry['mm'],entry['days'],strict=True),1):
        key=entry['name'],entry['year'],m
        assert data.setdefault(key,(p,w))==(p,w)
    annual[key[:2]]=entry['mm_reported'],entry['days_reported']
assert len(source['records'])==80
inputs=rows('inputs')
assert len(data)==len(inputs)==816
for r in inputs:
    s,y,m=r['station'],int(r['year']),int(r['month'])
    p,w=data[s,y,m]
    assert int(r['length_days'])==calendar.monthrange(y,m)[1]
    assert (p is None)==(r['printed_mm']=='')
    assert (w is None)==(r['printed_rain_days']=='')
    assert (p or 0)==float(r['credited_mm'])
    assert (w or 0)==int(r['counted_days'])
assert sum(r['printed_mm']=='' for r in inputs)==415
checks=rows('audit')
assert len(checks)==68
for r in checks:
    s,y=r['station'],int(r['year'])
    p10=sum(round(10*(data[s,y,m][0] or 0)) for m in range(1,13))
    w=sum(data[s,y,m][1] or 0 for m in range(1,13))
    assert (p10/10,w)==(float(r['month_sum_mm']),int(r['days_sum']))
    assert annual[s,y]==(float(r['month_table_total_mm']),int(r['month_table_days']))
    assert int(r['mm_differs'])==(len({p10/10,annual[s,y][0],float(r['annual_table_mm'])})>1)
    assert int(r['days_differ'])==(len({w,annual[s,y][1],int(r['annual_table_days'])})>1)
assert sum(int(r['mm_differs']) for r in checks)==8
assert sum(int(r['days_differ']) for r in checks)==1
gaps=rows('gaps')
assert len(gaps)==132
for r in gaps:
    s,y=r['station'],int(r['start_year'])
    k=3 if r['window']=='Jul–Sep' else 12
    records=[]
    for j in range(6,6+k):
        yr,mo=y+j//12,1+j%12
        records.append([yr,mo,0,data[s,yr,mo][1] or 0,calendar.monthrange(yr,mo)[1]])
    a,b=int(r['shortest_possible_max_gap_days']),int(r['longest_possible_max_gap_days'])
    assert a<=b
    best=replay.witness(records,a)
    assert len(best)==int(r['days'])
    assert max(map(len,''.join(map(str,best)).split('1')))==a
    pos=0
    for year,month,_,wet,n in records:
        assert sum(best[pos:pos+n])==wet
        pos+=n
    # A maximum can be realised with all wet days packed left before
    # one boundary and right after it. Try each possible boundary.
    def run(boundary):
        case=''.join(('1'*w+'0'*(n-w)) if i<boundary else ('0'*(n-w)+'1'*w)
                      for i,(_,_,_,w,n) in enumerate(records))
        return max(map(len,case.split('1')))
    assert b==max(map(run,range(k+1)))
for season,threshold,expected in [('Jul–Sep',7,(14,54,0)),('Jul–Sep',14,(2,66,0)),('Jul–Jun',180,(43,11,10))]:
    response=[r for r in gaps if r['window']==season]
    forced=sum(int(r['shortest_possible_max_gap_days'])>=threshold for r in response)
    excluded=sum(int(r['longest_possible_max_gap_days'])<threshold for r in response)
    assert (forced,len(response)-forced-excluded,excluded)==expected

# Calculate the most costly circular interval directly via prefix sums.
def capacity(events):
    if sum(events)<0:
        return None
    sums=[0,*itertools.accumulate(events*2)]
    return max(sums[i]-min(sums[i:i+len(events)+1]) for i in range(len(events)))


index={(r['station'],int(r['area_m2']),r['profile'],r['order'],r['design']):r for r in rows('tests')}
assert len(index)==396
for s,area,profile,rule in itertools.product(sorted({v[0] for v in data}),[50,100,200],
                                             ['flat','winter','summer'],['net','rain_first','demand_first']):
    # Units are 1/40 L including the mean month.
    catch=[round((data[s,y,m][0] or 0)*30*area) for y in range(2008,2025) for m in range(1,13)]
    want={'flat':[1000]*12,'summer':[500]*5+[2000]*4+[500]*3,'winter':[2000]*2+[500]*8+[2000]*2}[profile]
    def sequence(values):
        for j,a in enumerate(values):
            b=-40*want[j%12]
            yield from {'net':[a+b],'rain_first':[a,b],'demand_first':[b,a]}[rule]
    months=[sum(catch[i:120:12])//10 for i in range(12)]
    for name,c in [('mean',capacity(list(sequence(months)))),('decade',capacity(list(sequence(catch[:120])))),
                    ('5000L',200000),('10000L',400000)]:
        test=index.get((s,area,profile,rule,name))
        if c is None:
            assert test is None
            continue
        assert float(test['capacity_l'])==c/40
        level=lost=spill=miss=0
        for j,amount in enumerate(catch):
            if j==120:
                assert float(test['opening_2018_l'])==level/40
                lost=spill=miss=0
            claim=40*want[j%12]
            upfront=min(c,level+amount) if rule=='rain_first' else level if rule=='demand_first' else level+amount
            shortage=max(0,claim-upfront)
            excess=max(0,level+amount-claim+shortage-c)
            if rule=='rain_first':
                excess=max(0,level+amount-c)
            level+=amount-claim+shortage-excess
            assert 0<=level<=c
            lost+=shortage
            spill+=excess
            miss+=int(shortage>0)
        assert [float(test[key])*40 for key in ('unmet_l','spilled_l','end_l')]==[lost,spill,level]
        assert int(test['met_months'])==84-miss
print('Independent daily enumeration, source audit, circular capacities and historic accounts passed.')
subprocess.run(['node',str(ROOT/'tests/replay.cjs')],env=dict(os.environ,PYTHON=sys.executable),check=True)
