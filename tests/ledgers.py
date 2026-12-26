"""Independent arithmetic checks for the worked examples and exported datasets."""
from math import isclose, sqrt
from pathlib import Path
import csv
import sys

BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE/'tools'))
from economics import Scenario, WORKS, cases


def check_data():
    with (BASE/'docs/assets/zmerten.csv').open() as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==4 and rows[3]['rain_up_mm']==''
    assert [int(r['jun15_down_mm'])-int(r['jun15_up_mm']) for r in rows]==[26,18,25,-2]
    assert [int(r['feb20_down_mm'])-int(r['feb20_up_mm']) for r in rows]==[-29,-4,18,-13]
    assert [int(r['profile_awc_gain_down_mm']) for r in rows]==[324,331,448,10]
    assert round(sum(4500/.9**j for j in range(1,5)))==23587
    assert round(sum(5250*.9**j for j in range(4)))==18055
    assert isclose(20_000*.0000275-.2,.35)
    r,n=12_000*.0000275-.2,20_000*.0000275-.2
    assert round((n-r)/(n+r),3)==.458
    r=.9*.2+.1*.05
    n=.9*.25+.1*.45
    assert round((n-r)/(n+r),3)==.187
    for extra,low,hi in [(100,190,290),(200,203,277),(400,212,268)]:
        var=sum(a*a*p*(1-p)*(1-n/(a*100))/(n-1) for a,p,n in [(200,.8,100),(800,.1,extra)])
        assert (round(240-1.96*sqrt(var)),round(240+1.96*sqrt(var)))==(low,hi)
    print("Paired soil records, reflectance and independent map-area variance checks passed.")


def verify(s):
    out=s.totals()
    rate=s.discount
    horizon=10 if s.extension else 5
    setup=486100*s.setup_factor
    spend=[82000+setup]+[37000+setup*s.maintenance]*4+[22000+setup*s.maintenance]*5
    production=[0]*s.delay_years+[0,.5,.75]+[1]*7
    value=sum(1300*s.qualifying*factor*(1-s.attrition)**max(0,t-5)/(1+rate)**t
              for t,factor in enumerate(production[:horizon],1))
    costs=sum(amount/(1+rate)**time for time,amount in enumerate(spend[:horizon]))
    assert isclose(sum(spend[:5]),out['five_year_spend'])
    assert isclose(costs,out['pv_cost']) and isclose(value,out['pv_ha_year'])
    assert abs(out['balance']-(value*s.annual_value-costs))<1e-6
    if value:
        assert isclose(out['break_even_per_ha_year'],costs/value)
    else:
        assert out['break_even_per_ha_year'] is None
    return out


def check_money():
    assert WORKS==486100
    baseline=verify(Scenario())
    assert baseline['five_year_spend']==949428
    assert baseline['undiscounted_total']==1351088
    assert round(baseline['break_even_per_ha_year'],2)==250.59
    assert round(baseline['balance'])==-145535
    assert 1_000_000-baseline['five_year_spend']==50572
    for r,a,b in [(0,209.96,64612),(.03,233.51,-72284),(.05,250.59,-145535),(.1,298.29,-283015)]:
        x=verify(Scenario(discount=r))
        assert round(x['break_even_per_ha_year'],2)==a and round(x['balance'])==b
    for extra in [Scenario(qualifying=0),Scenario(delay_years=10),Scenario(extension=False)]:
        verify(extra)
    grid=[verify(s) for s in cases()]
    assert len(grid)==432
    assert sum(x['balance']>=0 for x in grid)==97
    assert sum(x['five_year_spend']<=1e6 for x in grid)==192
    assert sum(x['balance']>=0 and x['five_year_spend']<=1e6 for x in grid)==72
    with (BASE/'docs/data/finance-scenarios.csv').open() as f:
        exported=list(csv.DictReader(f))
    assert len(exported)==432
    for got,expect in zip(exported,grid):
        for k,v in expect.items():
            if isinstance(v,bool):
                assert got[k]==str(v)
            else:
                assert isclose(float(got[k]),v,abs_tol=1e-7)
    print("Ten-year valuation, five-year ceiling and 432 exported finance scenarios reconciled.")


if __name__=="__main__":
    check_data()
    check_money()
