"""An explicitly hypothetical service-value test for chapter 15.

All costs in illustrative constant US dollars. No interest rate or unit value
is a recommended local default. Replicate for each service before aggregation.
"""
import csv
from dataclasses import dataclass, asdict
from itertools import product
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]
RATES = ROOT / "data" / "niger-rates.csv"
with RATES.open(encoding="utf-8") as f:
    WORKS = sum(int(r["setup_usd_per_ha"])*int(r["quantity_ha"]) for r in csv.DictReader(f))


@dataclass(frozen=True)
class Scenario:
    discount: float = .05
    qualifying: float = .60
    maintenance: float = .12
    setup_factor: float = 1
    attrition: float = 0
    delay_years: int = 0
    annual_value: float = 220
    extension: bool = True

    def audit(self):
        if not (0 <= self.discount <= 1 and 0 <= self.qualifying <= 1 and 0 <= self.maintenance <= 1
                and self.setup_factor > 0 and 0 <= self.attrition <= 1 and self.delay_years >= 0
                and isinstance(self.delay_years, int) and self.annual_value >= 0):
            raise ValueError("Check scenario assumptions")

    def flows(self):
        self.audit()
        setup = WORKS * self.setup_factor
        for t in range(10 if self.extension else 5):
            # Programme year t+1. Spend at opening, benefits at closing.
            start = setup if t == 0 else 0
            upkeep = 0 if t == 0 else self.maintenance * setup
            regrowth = 6000
            access = 60000 if not t else 15000 if t < 5 else 0
            monitoring = 16000
            spend = start + upkeep + regrowth + access + monitoring
            stage = t + 1 - self.delay_years
            ramp = 0 if stage <= 1 else .5 if stage == 2 else .75 if stage == 3 else 1
            equivalent = 1300 * self.qualifying * ramp * (1-self.attrition)**max(0,t-4)
            yield dict(year=t+1, setup=start, upkeep=upkeep, regrowth=regrowth,
                       access_training=access, monitoring=monitoring, total_start=spend,
                       equivalent_end_ha=equivalent, value_end=equivalent*self.annual_value,
                       pv_cost=spend/(1+self.discount)**t,
                       pv_ha_year=equivalent/(1+self.discount)**(t+1),
                       pv_value=equivalent*self.annual_value/(1+self.discount)**(t+1))

    def totals(self):
        rows = list(self.flows())
        costs = sum(r['pv_cost'] for r in rows)
        benefits = sum(r['pv_value'] for r in rows)
        ha = sum(r['pv_ha_year'] for r in rows)
        return dict(**asdict(self),five_year_spend=sum(r['total_start'] for r in rows[:5]),
                    undiscounted_total=sum(r['total_start'] for r in rows),
                    pv_cost=costs,pv_value=benefits,pv_ha_year=ha,
                    break_even_per_ha_year=costs/ha if ha else None,
                    balance=benefits-costs,value_cost_ratio=benefits/costs)


def cases():
    for ro,sh,ma,mult,att,delay in product([0,.03,.05,.10],[.3,.6,.9],[.06,.12,.25],
                                           [.8,1,1.3],[0,.06],[0,2]):
        yield Scenario(ro,sh,ma,mult,att,delay)


def save_csv(path, rows):
    rows = list(rows)
    with path.open('w', newline='', encoding='utf-8') as f:
        writer=csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        for row in rows:
            writer.writerow({k: round(v, 7) if isinstance(v,float) else v for k,v in row.items()})


def build():
    dest = ROOT / 'docs' / 'data'
    dest.mkdir(exist_ok=True)
    copyfile(RATES, dest / 'niger-rates.csv')
    save_csv(dest/'annual-ledger.csv', Scenario().flows())
    save_csv(dest/'finance-scenarios.csv', (s.totals() for s in cases()))


if __name__ == '__main__':
    build()
    for s in [Scenario(discount=r) for r in [0,.03,.05,.10]]+[
        Scenario(extension=False), Scenario(qualifying=.3), Scenario(qualifying=.9),
        Scenario(delay_years=2), Scenario(attrition=.06), Scenario(setup_factor=1.3),
        Scenario(maintenance=.25), Scenario(maintenance=.25,setup_factor=1.3,attrition=.06,delay_years=2)
    ]:
        print(' '.join(f'{v:,.2f}' for v in list(s.totals().values())[8:]))
    grid=[s.totals() for s in cases()]
    print(len(grid),'cases. Non-negative balance:',sum(g['balance']>=0 for g in grid))
    print('Within five-year allowance:',sum(g['five_year_spend']<=1e6 for g in grid))
    print('Both:',sum(g['balance']>=0 and g['five_year_spend']<=1e6 for g in grid))

