"""Recompute the acacia forest chapter from litres per tree, without the build helpers."""
from fractions import Fraction as F
from math import isclose, sqrt
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT/'research/80-acacia-forest.md').read_text(encoding='utf-8')
figure = json.loads((ROOT/'data/figures.json').read_text(encoding='utf-8'))['80']


def rate(litres, spacing=7):
    return F(10000, spacing**2)*F(litres)*365/1000


water = 400000*365*F(9, 10)
assert water == 131_400_000
samr = rate(F(25, 2))
sidr, ghaf = F('10715')/F('4.9'), F('12777.1')/F('4.9')
expected = []
for value in (samr, sidr, ghaf, F(3750), F(15000)):
    area = water/value
    side = sqrt(area/100)
    assert f'| {round(value):,} | {round(area):,} | {side:.1f} |' in text, (float(value), float(area), side)
    expected.append(round(area/100))
assert [v for _, v in figure['series']] == expected
assert f'{sqrt(400000*365/samr/100):.1f} km' == '39.6 km'
assert round(rate(F(25, 2), 7)/rate(F(25, 2), 8)*100-100) == 31

# Forty by fifty, expressed as a dose, lies between measured use and the allocation basis.
dose = water/200000/F(10000, 49)/365*1000
assert round(float(dose), 1) == 8.8 and 2200/365 < dose < 10
assert round(1800/(.019*1900)) == 50
wide = rate(F(25, 2), 8)
assert round(wide) == 713 and round(sqrt(water/wide/100), 1) == 42.9
assert round(float(water/200000/F(10000, 64)/365*1000), 1) == 11.5

# Published Abu Dhabi extents and volumes.
assert [round(214e6/227800), round(155e6/189600), round(214e6/102852)] == [939, 818, 2081]
assert 2278-1896 == 382
assert round(13.5e6/189600) == 71 and round(155e6/13.5e6/365*1000) == 31
survival = F(27, 58)
assert .46 < survival < .47

# Prices as in chapter 35.
lift = 1000*9.81*300/.8/3_600_000
unit, power = 1+.06*lift, 3.5+lift
assert round(float(water)*unit/1e6) == 139 and round(float(samr)*unit) == 988
assert round(float(water)*power/1e6) == 594 and round(float(samr)*power, -1) == 4210
assert round(float(water)*55/45/1e6) == 161
assert round(float(samr)*power*.6/1000, 1) == 2.5 and round(float(samr)*power*.2/1000, 1) == .8
assert round(float(samr)*5*unit, -2) == 4900
assert round(float(water)*.45/1e6) == 59 and round(float(samr)*.45) == 419
assert round(float(water)*3/1e6) == 394 and round(float(samr)*3*.6/1000, 1) == 1.7
assert round(float(samr)*5*.45, -2) == 2100
assert isclose(float(water/samr)*10000/7/1000, 201600)
assert 360000/.1 == 3_600_000
total = 9_000_000*float(samr)
assert [round(total/1e9, 2), round(total*power/1e9, 1), round(total*unit/1e9, 1)] == [8.38, 37.9, 8.9]
assert round(total/float(water)) == 64

# Moving the supply every five years for twenty years.
block = water/samr
assert block == 141120
for share, ratio in ((F(1, 10), .4), (F(1, 4), 1), (survival, 1.9)):
    living = 4*block*share
    assert f'{round(living):,}' in text and round(float(living/block), 1) == ratio
assert 12*float(samr)/365 < 31
print('Acacia areas, Abu Dhabi rates, one-percent row and withdrawal cases passed.')
