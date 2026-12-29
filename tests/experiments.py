"""Independent checks for the field notebook, data and closing chapters."""
import csv
import json
from pathlib import Path
from math import isclose

from lxml import html

root = Path(__file__).resolve().parents[1]
site = root / 'docs'
tables = site / 'data'

def read(name):
    with (tables / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def page(name):
    return html.fromstring((site / (name + '.html')).read_text(encoding='utf-8'))

def close(expected, value):
    assert isclose(expected, float(value), abs_tol=0.000001), (expected,value)

studies = {int(r['proposal']):r for r in read('studies')}
proposals = read('proposals')
assert len(studies) == len(proposals) == 72
prices = {k:int(r['illustrative_study_usd']) for k,r in studies.items()}
assert sum(prices.values()) == 408139
assert len(page('ideas/index').xpath('//article[@class="choice"]'))==36
notebook = page('field')
assert len(notebook.xpath('//textarea[@maxlength="4000"]'))==12
assert notebook.xpath('//select[@id="which"]/option/@value')==[f'{k:02}' for k in range(1,73)]
for i,r in enumerate(proposals,1):
    key = f'{i:02}'
    assert int(r['proposal'])==i
    main = page('ideas/'+key).xpath('//main')[0]
    assert main.find('h1').text_content()==r['title']==studies[i]['title']
    assert f'Proposal {key} / {r["status"]} / Class {r["cost_band"]}' in main.text_content()
    assert '$'+format(prices[i],',') in main.text_content()
    assert f'../field.html?idea={key}#sheet' in main.xpath('.//@href')
    for ref in studies[i]['reference_keys'].split():
        assert '../research.html#ref-'+ref in main.xpath('.//@href')
    total = 0
    for row in main.xpath('.//tbody/tr'):
        n,rate,subtotal = [float(t.replace(',','')) for t in row.xpath('./td/text()')]
        close(n*rate,subtotal)
        total += subtotal
    close(prices[i],total)
refs = read('references')
records = json.loads((tables/'references.csl.json').read_text(encoding='utf-8'))
assert len(refs)==len(records)==1043
assert {r['id']:r['url'] for r in refs}=={r['id']:r['URL'] for r in records}
assert len({r['URL'] for r in records})==1006
print('Verified all study pages, notebook prompts, choices and bibliography export.')

# Match observations by slope, independently of source row order.
for name in ['avdat','egypt']:
    assert (root/'data'/(name+'.csv')).read_bytes()==(tables/(name+'.csv')).read_bytes()
raw = {(r['surface'],r['slope_pct']):r for r in read('avdat')}
plots = read('avdat-comparison')
assert len(raw)==20 and len(plots)==40
for r in plots:
    key = 'runoff_mm_'+r['season'].replace('/','_')
    slope = r['slope_pct']
    value = float(raw[r['surface'],slope][key])
    baseline = float(raw['Control',slope][key])
    rain = {'1965/66':90.7,'1966/67':69.3}[r['season']]
    close(value,r['runoff_mm'])
    close(100*value/rain,r['share_pct'])
    close(value-baseline,r['extra_mm'])
    close(100*(value-baseline)/baseline,r['change_pct'])
cells = json.loads(page('water').get_element_by_id('cells').text)
assert len(cells)==len(read('egypt'))==73
for r,e in zip(read('egypt'),cells):
    assert [int(r['table']),r['place'],r['grade'],round(10*float(r['treated_million_m3'])),int(r['stations'])]==e

gum = read('gum')
assert len(gum)==180
limited = negative = 0
for r in gum:
    planted = float(r['bearing_trees'])*float(r['kg_per_tree'])
    kg = min(planted,int(r['days_available'])/1.45)
    net = kg*int(r['cfa_kg'])-1.45*kg*int(r['cfa_day'])
    close(kg,r['sold_kg'])
    close(kg*1.45,r['days_used'])
    close(net,r['margin_before_other_costs_cfa'])
    limited += kg < planted
    negative += net < 0
assert (limited,negative)==(40,18)
power = read('power')
assert len(power)==810
positive = 0
for r in power:
    energy = float(r['added_m3'])*float(r['kwh_m3'])
    saved = float(r['gross_t'])*float(r['retained_share'])
    net = saved - energy*float(r['marginal_kg_kwh'])/1000
    close(net,r['difference_t'])
    close(1000*saved/energy,r['threshold_kg_kwh'])
    positive += net>0
assert positive==625
packages = {r['code']:int(r['total_usd']) for r in read('packages')}
assert len(packages)==8 and sum(packages.values())==105918
for r in read('packages'):
    assert sum(prices[int(k)] for k in r['studies'].split())==packages[r['code']]
portfolios = read('portfolios')
assert len(portfolios)==len({frozenset(r['packages'].split()) for r in portfolios})==255
for r in portfolios:
    cost = sum(packages[k] for k in r['packages'].split())
    close(cost,r['base_usd'])
    close(1.2*cost,r['high_usd'])
assert [sum(float(r[k])<=25000 for r in portfolios) for k in ('base_usd','high_usd')]==[19,12]
for r in read('shade'):
    coverage = 100*1950/(4000+int(r['extra_minutes']))
    close(coverage,r['after_pct'])
    close(coverage-37.5,r['paired_difference_pp'])
print('Verified Avdat comparisons, Egypt data, gum, electricity, portfolios and shade tables.')

