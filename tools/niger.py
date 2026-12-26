"""Chapter 51. Compare Niger's 2022 physical schedules with the 2024 USD assessment.
These are completely specified sensitivities. They are not bids, FX rates or forecasts.
"""
import csv
import json
from itertools import product
from fractions import Fraction as F
from economics import RATES, WORKS, save_csv
from manuscript import ROOT, DOCS

SOURCE=json.loads((ROOT/'data/niger-sheets.json').read_text(encoding="utf-8"))
SHEETS={r['activity']:r for r in SOURCE['sheets']}
with RATES.open(encoding="utf-8") as f:
    LINES={r['activity']:r for r in csv.DictReader(f)}
assert SHEETS.keys()==LINES.keys()
CROP='Agricultural half-moons'
PITS='Zai pits'
STONE='Stone bunds'
PASTURE='Pasture half-moons'


def local(name):
    return sum(SHEETS[name]['items_fcfa_per_ha'].values())


def ha(name):
    return int(LINES[name]['quantity_ha'])


def price(name):
    return int(LINES[name]['setup_usd_per_ha'])


def fraction_cost(name,amount):
    """Apply the share of this specific local package to the matching dollar rate."""
    return F(amount)*price(name)*ha(name)/local(name)


def catalogue():
    for name,row in SHEETS.items():
        total=local(name)
        assert total==row['stated_fcfa_per_ha']
        fields=row['items_fcfa_per_ha']
        for label,money in fields.items():
            yield dict(activity=name,technical_sheet=row['sheet'],source=row['source'],
                item=label,fcfa_per_ha=money,package_fcfa_ha=total,
                item_share_percent=100*money/total,assumed_ha=ha(name),
                item_fcfa_for_area=money*ha(name),package_usd_ha=price(name),
                assessment='A17',package_usd_for_area=ha(name)*price(name))


def schedule(crop_interval,pit_days,pit_percent,other_percent):
    """Four follow-up rounds. Price selected tasks instead of the 12% line."""
    assert crop_interval in [1,2] and 0<=pit_days<=100 and 0<=pit_percent<=100 and other_percent>=0
    care=F(WORKS*other_percent,100)
    open_pits=fraction_cost(PITS,pit_days*2000)
    pit_manure=fraction_cost(PITS,F(45000*pit_percent,100))
    crop=fraction_cost(CROP,45000)
    basic=WORKS+30000+120000+80000
    scheduled=F(basic)
    peak=0
    over_time=[]
    for year in range(2,6):
        amend=crop if (year-1)%crop_interval==0 else 0
        total=care+open_pits+pit_manure+amend
        over_time.append(total)
        peak=max(total,peak)
        scheduled+=total
    return dict(crop_interval_years=crop_interval,pit_days_each_year_ha=pit_days,
        pit_amendment_percent_each_year=pit_percent,other_care_percent_each_year=other_percent,
        crop_amendment_one_round_usd=float(crop),pit_labour_year_usd=float(open_pits),
        pit_amendment_year_usd=float(pit_manure),other_care_year_usd=float(care),
        **{f'year_{i+2}_work_usd':float(v) for i,v in enumerate(over_time)},
        peak_annual_work_usd=float(peak),four_year_work_usd=float(scheduled-basic),
        scheduled_total_usd=float(scheduled),headroom_usd=float(1000000-scheduled),
        fits_one_million=scheduled<=1000000)


def scenarios():
    for args in product((1,2),(10,25,50,100),(0,50,100),(3,6,12)):
        yield schedule(*args)


def build():
    dest=DOCS/'data'
    dest.mkdir(exist_ok=True)
    save_csv(dest/'niger-items.csv',catalogue())
    save_csv(dest/'niger-renewal.csv',scenarios())


if __name__=='__main__':
    build()
    budgets=list(scenarios())
    print(f"{len(SHEETS)} packages, {len(list(catalogue()))} lines")
    print(f"{sum(r['fits_one_million'] for r in budgets)} of {len(budgets)} hypothetical combinations fit one million.")

