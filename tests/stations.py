"""Check station sheets and chapter 49 with exact fractions and a different overlap formula."""
from pathlib import Path
import csv
import json
import itertools
import statistics
from fractions import Fraction

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'docs/data'
rows=json.loads((ROOT/'data/stations.json').read_text(encoding='utf-8'))['stations']
raw={s['id']:s for s in rows}
assert len(raw)==51 and len(set(r['country'] for r in rows))==13
assert [s for s,r in raw.items() if r.get("review")]==['62680']
assert raw['62680']['normal_p_mm'][4]==111.3


def read(name):
    with (DATA/(name+'.csv')).open(encoding="utf-8",newline="") as f:
        return list(csv.DictReader(f))


def near(a,b):
    assert abs(float(a)-float(b))<1e-6,(a,b)


def block(s):
    return [sum(s[(k+j)%12] for j in range(3)) for k in range(12)]


def tenths(arr):
    return [int(Fraction(str(n))*10) for n in arr]


stations=read('stations')
months=read('station-months')
sources=read('station-sources')
places=json.loads((DATA/'stations.geojson').read_text(encoding='utf-8'))['features']
assert len(stations)==len(sources)==len(places)==51 and len(months)==612
names='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
for row,url,place in zip(stations,sources,places):
    key=row['station']
    rec=raw[key]
    assert key==url['station']==place['id'] and key in url['table_locator']
    assert row['city']==url['city']==place['properties']['city']==rec['city']
    assert place['geometry']['coordinates']==[rec['longitude'],rec['latitude']]
    assert row['review']==rec.get('review','')==url['review']==place['properties']['review']
    p=tenths(rec['normal_p_mm'])
    t=tenths(rec['normal_t_c'])
    near(sum(p)/10,row['annual_sum_mm'])
    wet=block(p)
    hot=block(t)
    k=wet.index(max(wet))
    assert row['wettest_3mo']==names[k]+'–'+names[(k+2)%12]
    near(wet[k]/10,row['wettest_3mo_mm'])
    near(wet[hot.index(max(hot))]/10,row['hottest_3mo_mm'])
    near(sum(a*b for a,b in zip(p,t))/(10*sum(p)),row['p_weighted_monthly_mean_c'])
    m=[r for r in months if r['station']==key]
    assert [int(v['month']) for v in m]==list(range(1,13))
    assert [float(v['monthly_mean_c']) for v in m]==rec['normal_t_c']
    assert [float(v['precipitation_mm']) for v in m]==rec['normal_p_mm']
    assert all(v['review']==row['review'] for v in m)


def check(x,y):
    a=tenths(raw[x]['normal_p_mm'])
    b=tenths(raw[y]['normal_p_mm'])
    u,v=sum(a),sum(b)
    def similarity(other):
        absolute=sum(abs(i*v-j*u) for i,j in zip(a,other))
        return 100-50*Fraction(absolute,u*v)
    possible=[similarity(b[i:]+b[:i]) for i in range(12)]
    return Fraction(max(u,v),min(u,v)),possible[0],max(possible)


pairs=read('station-pairs')
assert len(pairs)==1275
assert {(d['station_a'],d['station_b']) for d in pairs}==set(itertools.combinations(raw,2))
for r in pairs:
    a,b=r['station_a'],r['station_b']
    ratio,o,m=check(a,b)
    near(ratio,r['ratio_larger_smaller'])
    near(o,r['monthly_overlap_percent'])
    near(m,r['rotated_overlap_percent'])
    assert r['close_within_10_percent']==str(ratio<=Fraction(11,10))
    assert bool(r['review'])==('62680' in (a,b))
assert [sum(r['rounding_test']==q for r in pairs) for q in ['within','outside','ambiguous']]==[46,1217,12]
for pct,n,med,bottom in [(1,7,28.4,3),(2,12,30.2,5),(5,26,35.1,9),(10,50,37.1,18),(20,97,38.6,32)]:
    scores=[float(r['monthly_overlap_percent']) for r in pairs if float(r['ratio_larger_smaller'])<=1+pct/100]
    assert len(scores)==n and round(statistics.median(scores),1)==med and sum(s<25 for s in scores)==bottom
skip=[r for r in pairs if r['close_within_10_percent']=='True' and not r['review']]
assert len(skip)==45 and sum(float(r['monthly_overlap_percent'])<25 for r in skip)==16
assert round(statistics.median(float(r['monthly_overlap_percent']) for r in skip),1)==41
lowest=min(skip,key=lambda r:float(r['monthly_overlap_percent']))
assert (lowest['station_a'],lowest['station_b'],lowest['best_rotation_months'])==('40190','61223','7')
print('Station records, GeoJSON, 612 months, 1,275 pairs, 15,300 rotations and sensitivity checks passed.')

