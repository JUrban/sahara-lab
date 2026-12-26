"""Chapter 50. All volumes in tenths of a litre internally. See research/50-cisterns.md.
The calendar is a repeating thought experiment made from station normals.
It is not an observed year or a storage recommendation.
"""
from atlas import STATIONS, MONTHS, BY_ID
from economics import save_csv
from manuscript import DOCS

SCHEDULES={
    'flat':[10000]*12,
    'summer':[20000 if 5<=i<=8 else 5000 for i in range(12)],
    'winter':[20000 if i in (10,11,0,1) else 5000 for i in range(12)]
}
AREA=100
PERCENT=75
CREDIT='Sahara Lab thought experiment based on JMA ClimatView monthly normals, 1991–2020'


def available(s,area=AREA,percent=PERCENT):
    assert area*percent%100==0
    return [v*area*percent//100 for v in s.p]


def drawdown(changes):
    """Maximum accumulated deficit on a repeating path. None means annual deficit."""
    if sum(changes)<0:
        return None
    deep=carry=0
    for v in changes*2:
        carry=max(0,carry-v)
        deep=max(deep,carry)
    return deep


def waver(q,d):
    """Largest possible cyclic deficit, over all 2^12 fixed event orders.

    For i..j distinct demand events, every intervening month's supply is
    unavoidable. At either end it may miss the interval. No interval longer
    than a year can increase the deficit when this exact year repeats.
    """
    if sum(q)<sum(d):
        return None
    best=(0,None,None)
    for i in range(12):
        amount=0
        for step in range(12):
            j=(i+step)%12
            amount+=d[j]
            if step>1:
                amount-=q[j-1]
            if amount>best[0]:
                best=(amount,i,j)
    return best


def thresholds(q,d):
    plans={'net': [v-z for v,z in zip(q,d)],
           'rain_first':[item for v,z in zip(q,d) for item in (v,-z)],
           'demand_first':[item for v,z in zip(q,d) for item in (-z,v)]}
    res={key:drawdown(plan) for key,plan in plans.items()}
    worst=waver(q,d)
    res['mixed_max']=None if worst is None else worst[0]
    return res


def simulate(q,d,cap,level,rule,first=0):
    """Step through one synthetic year from the chosen opening month."""
    assert 0<=level<=cap and rule in ('net','rain_first','demand_first')
    for k in range(12):
        i=(k+first)%12
        received=q[i]
        demand=d[i]
        opening=level
        pending=opening+(received if rule!='demand_first' else 0)
        if rule=='rain_first':
            pending=min(pending,cap)
        served=min(pending,demand)
        level=min(cap,opening+received-served) if rule!='rain_first' else pending-served
        spill=opening+received-served-level
        assert 0<=level<=cap and 0<=spill<=received
        yield dict(month=i+1,name=MONTHS[i],opening_l=opening/10,received_l=received/10,
                   demand_l=demand/10,used_l=served/10,short_l=(demand-served)/10,
                   spill_l=spill/10,end_l=level/10)


def repeat(q,d,cap,rule):
    # Every month is a clipped translation. Once total supply covers the
    # target, start full. For deficit years, start empty. One lap gives a
    # fixed periodic January level. Verify by the second lap.
    setting=cap if sum(q)>=sum(d) else 0
    first=list(simulate(q,d,cap,setting,rule))
    opening=round(first[-1]['end_l']*10)
    steady=list(simulate(q,d,cap,opening,rule))
    assert opening==round(steady[-1]['end_l']*10)
    return steady


def records():
    for s in STATIONS:
        q=available(s)
        for name,d in SCHEDULES.items():
            worst=waver(q,d)
            r=dict(station=s.id,city=s.city,review=s.review,profile=name,roof_m2=AREA,recovery_percent=PERCENT,
                   annual_supply_l=sum(q)/10,annual_target_l=sum(d)/10,
                   annual_gap_l=max(0,sum(d)-sum(q))/10)
            r.update({k+'_min_l':v/10 if v is not None else '' for k,v in thresholds(q,d).items()})
            r['mixed_first_month']=worst[1]+1 if worst else ''
            r['mixed_last_month']=worst[2]+1 if worst else ''
            r['source']=CREDIT
            yield r


def budgets():
    for s in STATIONS:
        q=available(s)
        for profile,d in SCHEDULES.items():
            for rule in ['net','rain_first','demand_first']:
                for cap in [1000,3000,5000,8000,12000]:
                    rows=repeat(q,d,10*cap,rule)
                    delivered=sum(round(10*r['used_l']) for r in rows)
                    spill=sum(round(10*r['spill_l']) for r in rows)
                    assert delivered+spill==sum(q)
                    yield dict(station=s.id,city=s.city,review=s.review,profile=profile,order=rule,
                        capacity_l=cap,opening_l=rows[0]['opening_l'],service_l=delivered/10,
                        annual_shortfall_l=(sum(d)-delivered)/10,annual_spill_l=spill/10,
                        months_fully_served=sum(r['short_l']==0 for r in rows),
                        volume_served_percent=100*delivered/sum(d),source=CREDIT)


def examples():
    for code in ['40190','61223','60735']:
        place=BY_ID[code]
        q=available(place)
        for profile,d in SCHEDULES.items():
            for rule in ['net','rain_first','demand_first']:
                cap=50000
                for season,rows in (('periodic',repeat(q,d,cap,rule)),('empty',simulate(q,d,cap,0,rule))):
                    for row in rows:
                        yield dict(station=code,city=place.city,profile=profile,order=rule,
                                   opening_mode=season,capacity_l=cap/10,**row,source=CREDIT)


def build():
    root=DOCS/'data'
    root.mkdir(exist_ok=True)
    save_csv(root/'roof-limits.csv',records())
    save_csv(root/'roof-service.csv',budgets())
    save_csv(root/'roof-months.csv',examples())


if __name__=='__main__':
    build()
    print('Stored 153 analytical tests, 2,295 service cases and 648 monthly rows.')
    for row in records():
        if row["station"] in ('40190','61223','60735','62019','60195','61024','61641','60135'):
            print(*[v for v in row.values() if v!=CREDIT])

