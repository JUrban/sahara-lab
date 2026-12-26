"""Recompute all three closing examples with exact arithmetic."""
from itertools import combinations
from fractions import Fraction as F

items = [(4916,2074,3294),(4029,4505,4315),(4920,3460,6670),(6530,8172,6436),
         (6144,5696,5945),(5354,2388,4830),(1507,1845,2218),(3685,2295,4690)]
sums = list(map(sum, items))
assert sum(sums)==105918
portfolios = [p for k in range(1,9) for p in combinations(range(8),k)]
assert len(portfolios)==255
for rate,one,two in ((100,8,11),(120,7,5)):
    fits = [p for p in portfolios if rate*sum(sums[i] for i in p)<=2500000]
    assert sum(len(p)==1 for p in fits)==one and sum(len(p)==2 for p in fits)==two
    assert max(map(len,fits))==2
    if rate==120:
        assert all(6 in p for p in fits if len(p)==2)
assert 6530 + 8172/2 + 6436/4 == 12225

before = [20,25,30,15]
after = [60,55,45,35]
comparison = [30,35,40,45]
change = [x-y for x,y in zip(after,comparison)]
assert sum(change)/4==11.25
assert sum(before)*10==900 and sum(after)*10==1950 and sum(comparison)*10==1500
assert F(1950,5200)==F(1500,4000)
assert F(1950,6000)-F(1500,4000)==F(-5,100)
assert (6000-1950)-(4000-1500)==1550
assert F(675000*9,10*15000)==F(81,2)
water = 9000000*15000
assert water==135_000_000_000
assert water//675000==200000
assert round(water*452/100/1e9)==610
assert round(water*106/100/1e9)==143
print("Checked study portfolios, shade counts and water comparisons.")
