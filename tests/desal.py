"""Check the desalination scenarios with a separate dispatch and hand arithmetic."""
from math import isclose
from pathlib import Path
import csv
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'tools'))
import desal as D

text = (ROOT/'research/81-cheap-water.md').read_text(encoding='utf-8')
with (ROOT/'docs/data/desalination-cases.csv').open(encoding='utf-8', newline='') as f:
    rows = [{k: v if k in ('water', 'supply') else float(v) for k, v in r.items()} for r in csv.DictReader(f)]
assert len(rows) == 15
find = {(r['water'], r['supply'], r['interest']): r for r in rows}


def annual(rate, years):
    """Level payment found by discounting, not by the closed formula."""
    return 1/sum((1+rate)**-t for t in range(1, years+1))


def replay(solar, wind, battery, kwh):
    """Energy ledger in kWh. Checks conservation as well as output."""
    sun, air = D.weather()
    store = opening = battery*.45
    for lap in range(2):
        opening, made, spilled, supplied, lost = store, 0, 0, 0, 0
        for s, a in zip(sun, air):
            supply = solar*s+wind*a
            direct = min(kwh, supply)
            charge = min(supply-direct, battery*.5, (battery*.9-store)/.94)
            draw = min(kwh-direct, battery*.5, store*.94)
            store += charge*.94-draw/.94
            lost += charge*.06+draw*(1/.94-1)
            spilled += supply-direct-charge
            supplied += supply
            made += direct+draw
            assert -1e-7 <= store <= battery*.9+1e-7
    assert isclose(supplied, made+spilled+lost+store-opening, abs_tol=1e-5)
    return made/kwh/len(sun)


sun, air = D.weather()
assert len(sun) == len(air) == 2016 and isclose(sum(sun)/2016, .27, abs_tol=1e-4)
assert isclose(sum(air)/2016, .47, abs_tol=1e-4) and max(sun+air) <= 1
for r in rows:
    size = [24*r[k] for k in ('solar_kw_per_m3_day', 'wind_kw_per_m3_day', 'battery_kwh_per_m3_day')]
    use = replay(*size, r['kwh_per_m3'])*.95
    assert isclose(use, r['share_of_year_used'], abs_tol=2e-5), (r, use)
    plant = r['plant_usd_per_m3_day']*annual(r['interest'], 30)/365/use
    assert isclose(plant, r['plant_usd_m3'], rel_tol=1e-4)
    assert isclose(sum(r[k] for k in r if k.endswith('_usd_m3') and k != 'total_usd_m3'), r['total_usd_m3'], abs_tol=1e-6)

# A coarse independent sweep must not find a cheaper seawater design.
best = find['seawater', 'sun, wind and batteries', .06]['total_usd_m3']
for solar in range(0, 25, 4):
    for wind in range(0, 13, 3):
        for battery in range(0, 61, 12):
            if solar+wind:
                assert D.price(solar, wind, battery, D.SEA)['total'] > best-1e-4
assert D.price(0, 0, 0, D.SEA) is None
assert D.running(1e6, 1e6, 0, 3) <= 1

for supply, label in (('sun only', 'Sun only'), ('wind only', 'Wind only'), ('sun and wind', 'Sun and wind'),
                      ('sun and batteries', 'Sun and batteries'),
                      ('sun, wind and batteries', 'Sun, wind and batteries')):
    low, high = (find['seawater', supply, r] for r in (.06, .1))
    line = f"| {label} | ${low['total_usd_m3']:.2f} | ${high['total_usd_m3']:.2f} | {low['share_of_year_used']:.0%} |"
    assert line in text, line
cents = [round(100*find['seawater', s, .06]['total_usd_m3']) for s in
         ('sun only', 'sun only, panels free', 'wind only', 'sun and batteries', 'sun, wind and batteries')]
assert cents == [v for _, v in json.loads((ROOT/'data/figures.json').read_text(encoding='utf-8'))['81']['series']]
assert f"{find['seawater', 'sun and batteries at China price', .06]['total_usd_m3']:.2f}" == '0.43'
assert f"{find['small seawater', 'sun and batteries', .08]['total_usd_m3']:.2f}" == '1.25'
low, high = (find['brackish, '+k, 'sun and batteries', r]['total_usd_m3'] for k, r in (('low', .06), ('high', .08)))
share = (4-2)/(4-.15)
assert (round(low, 2), round(high, 2)) == (.23, .37) and round(share, 2) == .52
assert (round(low*share, 2), round(high*share, 2)) == (.12, .19) and round(share*.25/.75, 2) == .17
assert .03 < (1.5-.3)/(35-.3) < .04
big = find['seawater', 'sun and batteries', .06]
assert round(big['solar_kw_per_m3_day']*400, 0) == 225 and round(big['battery_kwh_per_m3_day']*400, -1) == 710

# Hassyan, Dakhla and the still, by hand.
daily = 180e6*4.54609/1000
assert round(daily, -3) == 818000 and round(914e6/daily, -1) == 1120
capital = 914e6*annual(.06, 30)/(daily*365*.95)
assert round(capital, 2) == .23 and .035 < .365-capital-.09 < .045
assert round(2.6e9/10*annual(.06, 25)/37e6, 2) == .55
still = 2200*.35/650
assert round(still, 1) == 1.2 and round(2200*.2/3) == 147
acacia = 10000/49*12.5*365/1000
assert round(acacia/still) == 786 and round(acacia/(2200*.2/3), 1) == 6.3
assert 30e6/5000 == 6000 and 6000*.45 == 2700 and 6000*.6 == 3600
print('Fifteen plants, energy ledgers, blending, Hassyan, Dakhla and still calculations passed.')
