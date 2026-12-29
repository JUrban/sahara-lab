"""Cost of farm water from a desalination plant with its own sun, wind and batteries.

Everything here is a scenario for chapter 81. The weather is synthetic: six blocks
of fourteen days at 24 degrees north, scaled to assumed annual yields. It is not a
record from Dakhla or any other site. Pretreatment restarts, minimum loads, ramping
wear, storms, financing fees, land, wells, conveyance and brine disposal inland are
left out, which flatters plants that stop every night.
"""
from functools import lru_cache
from pathlib import Path
import math
import random

from economics import save_csv

STORE = Path(__file__).resolve().parents[1]/'docs'/'data'
HOURS = 2016
SOLAR_YIELD, WIND_YIELD = .27, .47   # share of rated output over the year
AVAILABLE = .95                      # hours the plant is not under repair
ONE_WAY, USABLE, C_RATE = .94, .9, .5
SEA = dict(plant=1000, kwh=3.0, other=.09, rate=.06, solar=450, wind=900, battery=109*1.2)


def scaled(values, mean):
    k = 1.0
    for _ in range(60):
        k *= mean*len(values)/sum(min(1, v*k) for v in values)
    return tuple(min(1, v*k) for v in values)


@lru_cache(None)
def weather():
    rng = random.Random(81)
    lat, sun = math.radians(24), []
    for block in range(6):
        for day in range(14):
            n = 15+67*block+day
            tilt = math.radians(23.45*math.sin(2*math.pi*(284+n)/365))
            clear = min(1, max(.35, rng.gauss(.93, .08)))
            for h in range(24):
                angle = math.radians(15*(h-11.5))
                height = math.sin(lat)*math.sin(tilt)+math.cos(lat)*math.cos(tilt)*math.cos(angle)
                sun.append(clear*height**.55 if height > .02 else 0.0)   # single-axis tracking
    state, wind = 0.0, []
    for h in range(HOURS):
        state = .97*state+math.sqrt(1-.97**2)*rng.gauss(0, 1)
        speed = max(0, 9+2.6*state+math.sin(2*math.pi*(h % 24-10)/24))
        wind.append(min(1, max(0, (speed**3-27)/(12**3-27))))
    return scaled(sun, SOLAR_YIELD), scaled(wind, WIND_YIELD)


def running(solar, wind, battery, kwh):
    """Mean output of a plant rated 1 m3/h. Power in kW, battery in kWh."""
    sun, air = weather()
    room, limit = battery*USABLE, battery*C_RATE
    made = 0.0
    store = room/2
    for lap in range(2):                 # the second lap starts from the first one's store
        made = 0.0
        for s, a in zip(sun, air):
            power = solar*s+wind*a
            if power >= kwh:
                store = min(room, store+min(power-kwh, limit)*ONE_WAY)
                made += 1
            else:
                give = min(kwh-power, limit, store*ONE_WAY)
                store -= give/ONE_WAY
                made += (power+give)/kwh
    return made/HOURS


def yearly(rate, years):
    return rate/(1-(1+rate)**-years)


def price(solar, wind, battery, case):
    use = running(solar, wind, battery, case['kwh'])*AVAILABLE
    if use <= 0:
        return None
    water = 8760*use
    r = case['rate']
    parts = dict(plant=case['plant']*24*yearly(r, 30)/water,
                 solar=solar*(case['solar']*yearly(r, 30)+(6 if case['solar'] else 0))/water,
                 wind=wind*(case['wind']*yearly(r, 25)+25)/water,
                 battery=battery*(case['battery']*yearly(r, 15)+1.5)/water)
    return dict(parts, other=case['other'], total=sum(parts.values())+case['other'], use=use)


def cheapest(sources, case):
    """Shrinking coordinate search over kW of sun, kW of wind and kWh of battery."""
    k = case['kwh']
    best, start = None, [4*k if 's' in sources else 0, 2*k if 'w' in sources else 0,
                         12*k if 'b' in sources else 0]
    active = [i for i, s in enumerate('swb') if s in sources]
    x, step = start, [2*k, k, 6*k]
    best = price(*x, case)
    while max(step[i] for i in active) > .01*k:
        moved = False
        for i in active:
            for sign in (1, -1):
                y = list(x)
                y[i] = max(0, y[i]+sign*step[i])
                trial = price(*y, case) if y != x and (y[0] or y[1]) else None
                if trial and trial['total'] < best['total']-1e-9:
                    x, best, moved = y, trial, True
        if not moved:
            step = [s/2 for s in step]
    return x, best


def cases():
    sea = SEA
    tests = []
    for rate in (.06, .10):
        for sources, name in (('s', 'sun only'), ('w', 'wind only'), ('sw', 'sun and wind'),
                              ('sb', 'sun and batteries'), ('swb', 'sun, wind and batteries')):
            tests.append(('seawater', name, sources, dict(sea, rate=rate)))
    tests += [('seawater', 'sun only, panels free', 's', dict(sea, solar=0)),
              ('seawater', 'sun and batteries at China price', 'sb', dict(sea, battery=75*1.2)),
              ('small seawater', 'sun and batteries', 'sb',
               dict(sea, plant=2500, kwh=4.0, other=.30, rate=.08, solar=700)),
              ('brackish, low', 'sun and batteries', 'sb',
               dict(sea, plant=500, kwh=.9, other=.07, solar=600)),
              ('brackish, high', 'sun and batteries', 'sb',
               dict(sea, plant=800, kwh=.9, other=.10, rate=.08, solar=600))]
    for water, name, sources, case in tests:
        (solar, wind, battery), result = cheapest(sources, case)
        yield dict(water=water, supply=name, interest=case['rate'], plant_usd_per_m3_day=case['plant'],
                   kwh_per_m3=case['kwh'], solar_kw_per_m3_day=solar/24, wind_kw_per_m3_day=wind/24,
                   battery_kwh_per_m3_day=battery/24, share_of_year_used=result['use'],
                   plant_usd_m3=result['plant'], solar_usd_m3=result['solar'], wind_usd_m3=result['wind'],
                   battery_usd_m3=result['battery'], other_usd_m3=result['other'], total_usd_m3=result['total'])


def build():
    STORE.mkdir(exist_ok=True)
    save_csv(STORE/'desalination-cases.csv', cases())


if __name__ == '__main__':
    build()
    for row in cases():
        print(' '.join(f'{v:.3f}' if isinstance(v, float) else str(v) for v in row.values()))
