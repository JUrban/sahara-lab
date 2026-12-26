"""Recompute schedules and verify storage thresholds with an independent forward recurrence."""
from pathlib import Path
from math import isclose, ceil
from itertools import product
from statistics import median
import csv
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
import reliability as R


def read(name):
    with (ROOT/'docs'/'data'/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))


def schedules():
    months=read("tree-allocations.csv")
    assert len(months)==12
    days=[int(row['days']) for row in months]
    assert sum(days)==365
    # E36 table 1 sums of 365 per-tree irrigation doses in litres.
    for name,total,unweighted in zip(['ghaf_ground','sidr_ground','ghaf_treated','sidr_treated'],
                                     [15325.5,12855.7,12777.1,10715],[41.9,35.2,34.9,29.3]):
        amounts=[float(row[name+'_m3_per_ha']) for row in months]
        assert isclose(sum(amounts)*4.9,total)
        assert round(sum(x*4.9/n for x,n in zip(amounts,days))/12,1)==unweighted
    poplar=sum(float(row['poplar_model_m3_per_ha']) for row in months)
    assert isclose(poplar,31103.9)
    assert isclose(2488.48/(poplar/10),.8,abs_tol=.0001)
    assert ceil(1000/(23*.31))==141 and ceil(1000/(14*.19))==376
    for water,twh,bill in [(10715/4.9,89.0,20.9),(12777.1/4.9,106.1,24.9),
                            (3750,152.6,35.8),(15_000,610.5,143.3),(poplar,1265.8,297.1)]:
        lift=1000*9.81*300/.8/3_600_000
        amount=9_000_000*water
        assert round(amount*(3.5+lift)*1e-9,1)==twh
        assert round(amount*(1+.06*lift)*1e-9,1)==bill
    print("Four irrigation profiles, poplar, shade equivalents and five one-percent comparisons passed.")


def accepts(capacity,area,first,gap,f):
    # Independent of the timing helpers used by the backward recurrence.
    # Spare capacity is time-varying when storage loses water.
    last=first+2 if gap is None else first+gap+5
    level=capacity
    for t in range(1,max(365,last)+1):
        summer=152<=t<=241
        day_rate=3240 if summer else 1795500/275
        used=120*area if summer else 7200*area/275
        if first<=t<=first+2 or gap is not None and last-2<=t<=last:
            day_rate=0
        level=min(capacity,level*(1-f)+day_rate-used)
        if level< -1e-6:
            return False
    return True


def outages():
    rows=read("outages.csv")
    assert len(rows)==64
    seen=set()
    passed=0
    for r in rows:
        gap=None if r["operating_days_between"]=="single" else int(r["operating_days_between"])
        loss=float(r["daily_loss_fraction"])
        area=int(r["area_ha"])
        seen.add((area,loss,gap))
        sizes=[R.minimum(d,gap,area,loss) for d in range(1,366)]
        assert int(r['first_day_cases'])==len(sizes)==365
        assert int(r['first_worst_start'])==sizes.index(max(sizes))+1
        assert int(r['days_off'])==(3 if gap is None else 6)
        for name,qty in [('worst_m3',max(sizes)),('best_m3',min(sizes)),('median_m3',median(sizes))]:
            assert isclose(float(r[name]),qty,abs_tol=1e-7)
        assert int(r['starts_served_with_9000'])==sum(v<=9000.0000001 for v in sizes)
        if not loss:
            expected=max(360*area,0 if gap is None else 720*area-gap*(3240-120*area))
            assert isclose(max(sizes),expected)
        for first,threshold in enumerate(sizes,1):
            assert accepts(threshold,area,first,gap,loss),(r,first,threshold)
            assert not accepts(threshold-.01,area,first,gap,loss),(r,first,threshold)
            passed+=1
    assert seen==set(product((5,20,25,27),(0,.001),(None,0,5,10,20,30,38,45)))
    assert passed==23360
    assert isclose(R.minimum(160,10,21.5625,0),9000)
    assert isclose(R.minimum(160,0,12.5,0),9000)
    daily=read('two-outages.csv')
    assert len(daily)==365
    last=9000
    for row in daily:
        assert isclose(float(row["opening"]),last)
        compare=float(row["opening"])+float(row["incoming"])-float(row["loss"])
        last=float(row['closing'])
        assert isclose(compare,float(row["used"])+float(row["spill"])+last,abs_tol=1e-6)
        assert isclose(float(row["demand"])-float(row["used"]),float(row["short"]),abs_tol=1e-6)
    assert [(int(r['day']),float(r['short'])) for r in daily if float(r['short'])>0]==[
        (173,600),(174,3000),(175,3000)]
    assert isclose(sum(float(r["demand"]) for r in daily),450000)
    assert isclose(sum(float(r["incoming"]) for r in daily),2_087_100-6*3240)
    print(f"{passed:,} outage calendars passed at the threshold and failed 0.01 m³ below it.")


if __name__=='__main__':
    schedules()
    outages()
