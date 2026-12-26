"""Tree-water comparisons and two interruptions at an imaginary town.

All geometry, outage dates, service targets, prices and comparison rules are
scenarios. The four Abu Dhabi schedules derive from E36 Table 1 with E37 §3.6.
The poplar schedule is G21 Table 4. These are rounded estimates, not daily
observations, plant-care advice, or a recommendation to move a species.
"""
from calendar import monthrange
from itertools import product
from pathlib import Path
from statistics import median

from economics import save_csv

STORE = Path(__file__).resolve().parents[1] / "docs" / "data"
DAYS = tuple(monthrange(2026, m)[1] for m in range(1, 13))
DOSES = {
    # Nominal litres per tree per day with the study's 7 m square grid.
    "ghaf_ground": (24.4,24.8,33.4,42.2,49,52.6,52.2,52.8,49.4,46.4,39.6,35.9),
    "sidr_ground": (30,29.7,33.4,33.8,29.4,31.5,36.5,38.4,41.2,43.1,36.9,38.3),
    "ghaf_treated": (20.3,20.6,27.9,35.2,40.9,43.8,43.5,44,41.2,38.7,33,30),
    "sidr_treated": (25,24.8,27.9,28.1,24.5,26.3,30.4,32,34.3,35.9,30.8,31.9)
}
# Luxor working estimate in gross millimetres per day, already adjusted for efficiency.
POPLAR = (2.81,4.02,5.81,8.48,11.3,14.42,15.7,15.15,12.11,6.34,3.92,1.92)


def month_profiles():
    for k,days in enumerate(DAYS):
        row={"month":k+1,"days":days}
        for name,doses in DOSES.items():
            row[name+"_m3_per_ha"]=doses[k]*10/49*days
        row["poplar_model_m3_per_ha"]=POPLAR[k]*10*days
        yield row


HOT = range(152,242)  # 90 consecutive model days, one-based
AREAS = (5,20,25,27)
GAPS = (None,0,5,10,20,30,38,45)  # None means only the first interruption
LOSSES = (0,.001)
TEST_VOLUME = 9000


def season(area,day):
    """Ordinary flow before a shutdown, then gross demand. Guide p. 35."""
    if 1+(day-1)%365 in HOT:
        return 4500*.8*.9, area*100*1.2
    return (2_400_000-4500*90)*.9/275, area*(15000-100*90)*1.2/275


def outage(first, gap):
    """Three days off, gap full operating days, three days off. No year clipping."""
    if first not in range(1,366) or (gap is not None and not 0<=gap<=359):
        raise ValueError('Day or separation outside model domain')
    affected={first+i for i in range(3)}
    if gap is not None:
        affected.update(first+3+gap+i for i in range(3))
    return affected


def minimum(start, gap, area, loss):
    """Backward balance. Full at opening, no required end stock.

    If tomorrow needs Q then this morning needs max(0,(Q+d-s)/(1-loss)).
    The store must hold each such requirement, not just the first.
    """
    if area<0 or not 0<=loss<1:
        raise ValueError("Check area and storage loss")
    affected=outage(start,gap)
    need=peak=0.0
    for t in range(max(365,max(affected)),0,-1):
        flow,demand=season(area,t)
        if t in affected:
            flow=0.0
        need=max(0.0,(need+(demand-flow))/(1-loss))
        peak=max(need,peak)
    return peak


def replay(start,gap,area,loss,capacity,initial=None):
    """Forward balance with a volume cap and spill. No borrowing or catch-up."""
    affected=outage(start,gap)
    store=capacity if initial is None else initial
    if not (0<=store<=capacity and 0<=loss<1 and area>=0):
        raise ValueError("Check store, area and loss")
    for day in range(1,max(365,max(affected))+1):
        flow,demand=season(area,day)
        incoming=0 if day in affected else flow
        lost=store*loss
        available=store-lost+incoming
        used=min(demand,available)
        end=min(capacity,available-used)
        yield dict(day=day,hot=1+(day-1)%365 in HOT,off=day in affected,opening=store,loss=lost,
                   incoming=incoming,demand=demand,used=used,short=demand-used,
                   spill=available-used-end,closing=end)
        store=end


def cases():
    for area,loss,gap in product(AREAS,LOSSES,GAPS):
        records=[minimum(day,gap,area,loss) for day in range(1,366)]
        yield dict(area_ha=area,daily_loss_fraction=loss,
                   operating_days_between="single" if gap is None else gap,
                   days_off=3 if gap is None else 6,first_day_cases=len(records),
                   best_m3=min(records),median_m3=median(records),worst_m3=max(records),
                   first_worst_start=records.index(max(records))+1,
                   starts_served_with_9000=sum(x<=TEST_VOLUME+1e-7 for x in records))


def build():
    STORE.mkdir(exist_ok=True)
    save_csv(STORE/'tree-allocations.csv',month_profiles())
    save_csv(STORE/'outages.csv',cases())
    save_csv(STORE/'two-outages.csv',replay(160,10,25,0,TEST_VOLUME))


if __name__=="__main__":
    build()
    for key in list(month_profiles())[0]:
        if key.endswith("per_ha"):
            print(key,sum(r[key] for r in month_profiles()))
    for r in cases():
        if r["area_ha"]==25 or r["operating_days_between"]==10:
            print(" ".join(str(round(x,4) if isinstance(x,float) else x) for x in r.values()))
