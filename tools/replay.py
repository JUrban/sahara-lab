"""Chapters 54–55. Reconstruct monthly accounts while retaining source gaps.

Depth is in tenths of a millimetre and volume is in 1/240000 litre.
All planning quantities are integers, including the 10-year mean month.
"""
from __future__ import annotations
import calendar
import json
from fractions import Fraction as F
from html import escape
from pathlib import Path

import rainpanel
from rainpanel import ROOT,DATA
from roof import drawdown

RAW=ROOT/'data'/'niger-rain-months.json'
PROFILES=('flat','summer','winter')
RULES=('net','rain_first','demand_first')
UNIT=240000
PLAN=120
PERIODS=((7,3,'Jul–Sep'),(7,12,'Jul–Jun'))
MONTHS=('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec')


def stations():
    records=json.loads(RAW.read_text(encoding='utf-8'))['records']
    panel=rainpanel.rain()[1]
    index={}
    compare=[]
    inputs=[]
    for r in records:
        s,y=r['name'],r['year']
        months=index.setdefault(s,{})
        a,d,key=panel[s,y]
        entries=[]
        for i,(depth,wet) in enumerate(zip(r['mm'],r['days'],strict=True),1):
            p10=int(F(str(depth or 0))*10)
            days=calendar.monthrange(y,i)[1]
            assert (wet or 0)<=days and p10>=0
            entries.append([y,i,p10,wet or 0,days,depth is None,wet is None])
        if y in months:
            assert months[y]==entries
        months[y]=entries
        if key!=r['key']:
            continue
        for m in entries:
            inputs.append([s,key,y,m[1],m[4],None if m[5] else m[2]/10,None if m[6] else m[3],m[2]/10,m[3]])
        total=sum(v[2] for v in entries)/10
        count=sum(v[3] for v in entries)
        compare.append([s,key,y,total,r['mm_reported'],a,count,r['days_reported'],d,
                        int(total!=a or total!=r['mm_reported']),int(count!=d or count!=r['days_reported'])])
    series={s:[v for y in range(2008,2025) for v in vals[y]] for s,vals in index.items()}
    assert len(series)==4 and all(len(row)==204 for row in series.values())
    return series,inputs,compare


def dry_bounds(records):
    """Smallest and largest possible longest dry run given monthly counts.

    A dry gap may cross a month boundary. For the lower bound, in every
    block of months all dry days have to fit between and around wet days.
    For the upper bound, push any wet days to the outsides of the block.
    """
    lo=hi=0
    for i in range(len(records)):
        nr=nd=0
        for j in range(i,len(records)):
            wet,length=records[j][3:5]
            nd+=length-wet
            nr+=wet
            lo=max(lo,(nd+nr)//(nr+1))
            inside=nr-records[i][3]-(wet if j>i else 0)
            if not inside:
                hi=max(hi,nd)
    return lo,hi


def witness(records,limit):
    """Construct a calendar with as little dry carry as possible."""
    slots=[]
    carry=0
    for r in records:
        wet,days=r[3:5]
        available=days-wet
        for _ in range(wet):
            before=min(available,limit-carry)
            slots.extend([0]*before+[1])
            available-=before
            carry=0
        if available+carry>limit:
            return None
        slots.extend([0]*available)
        carry+=available
    return slots


def spells(series):
    for name,rows in series.items():
        for m,count,label in PERIODS:
            for start in range(m-1,len(rows)-count+1,12):
                block=rows[start:start+count]
                a,b=dry_bounds(block)
                assert witness(block,a) is not None and witness(block,a-1) is None
                yield [name,block[0][0],label,sum(r[4] for r in block),
                       sum(r[3] for r in block),sum(r[2] for r in block)/10,a,b]


def stream(rows,area=100,recovery=75,annual=12000,profile='flat'):
    for r in rows:
        i=r[1]
        parts=2 if profile=='flat' else 4 if (6<=i<=9 if profile=='summer' else i in (1,2,11,12)) else 1
        yield (r[2]*area*recovery*(UNIT//1000),annual*parts*(UNIT//24))


def changes(q,d,rule):
    if rule=='net':
        return (q-d,)
    if rule=='rain_first':
        return q,-d
    if rule=='demand_first':
        return -d,q
    raise ValueError(rule)


def simulate(plan,rule,cap,opening):
    rows=[]
    for q,d in plan:
        start=opening
        gap=spill=0
        for x in changes(q,d,rule):
            opening+=x
            gap+=max(0,-opening)
            spill+=max(0,opening-cap)
            opening=min(cap,max(0,opening))
        assert start+q==(d-gap)+spill+opening
        rows.append([start,q,d,d-gap,gap,spill,opening])
    return rows


def models(plan,rule):
    fit=plan[:PLAN]
    average=[(sum(row[0] for row in fit[i::12])//10,fit[i][1]) for i in range(12)]
    def size(p):
        return drawdown([a for q,d in p for a in changes(q,d,rule)])
    return size(average),size(fit)


def test(plan,rule,cap,initial='empty'):
    calibration=simulate(plan[:PLAN],rule,cap,cap if initial=='full' else 0)
    rows=simulate(plan[PLAN:],rule,cap,calibration[-1][-1])
    return rows


def substitutions():
    return json.loads(RAW.read_text(encoding='utf-8'))['comparisons']


def alternative(rows,other):
    """Replace one reported amount sequence. Do not rewrite counts."""
    revised=[r[:] for r in rows]
    for i,new in enumerate(other['mm']):
        idx=(other['year']-2008)*12+other['start']-1+i
        revised[idx][2]=int(F(str(new))*10)
    return revised


def sensitivity(series):
    for other in substitutions():
        name=other['name']
        original=series[name]
        revised=alternative(original,other)
        for profile in PROFILES:
            baseline=list(stream(original,profile=profile))
            changed=list(stream(revised,profile=profile))
            for rule in RULES:
                for style,c in zip(('mean','decade'),models(baseline,rule)):
                    current=test(baseline,rule,c)
                    swap=test(changed,rule,c)
                    def total(tmp):
                        return [sum(r[4]==0 for r in tmp),sum(r[4] for r in tmp)/UNIT]
                    yield [other['key'],name,other['year'],profile,rule,style,c/UNIT,*total(current),*total(swap)]


def build():
    series,inputs,compare=stations()
    export=rainpanel.export
    export('replay-inputs','station key year month length_days printed_mm printed_rain_days credited_mm counted_days',inputs)
    export('replay-audit','station key year month_sum_mm month_table_total_mm annual_table_mm days_sum month_table_days annual_table_days mm_differs days_differ',compare)
    export('replay-gaps','station start_year window days rain_days rain_mm shortest_possible_max_gap_days longest_possible_max_gap_days',spells(series))
    export('replay-sources','key station year month mm note source_table',
           [[item['key'],item['name'],item['year'],item['start']+i,v,item['note'],item.get('locator','')]
            for item in substitutions() for i,v in enumerate(item['mm'])])
    export('replay-sensitivity','key station year profile order design capacity_l national_met national_unmet_l alternative_met alternative_unmet_l',sensitivity(series))
    detail=[]
    result=[]
    for name,rows in series.items():
        for area in (50,100,200):
            for profile in PROFILES:
                plan=list(stream(rows,area,profile=profile))
                for rule in RULES:
                    short,long=models(plan,rule)
                    for label,c in [('mean',short),('decade',long),('5000L',5000*UNIT),('10000L',10000*UNIT)]:
                        if c is None:
                            continue
                        checks=test(plan,rule,c)
                        gap=sum(t[4] for t in checks)
                        miss=sum(t[4]>0 for t in checks)
                        spill=sum(t[5] for t in checks)
                        result.append([name,area,profile,rule,label,c/UNIT,checks[0][0]/UNIT,84-miss,
                                       gap/UNIT,spill/UNIT,checks[-1][-1]/UNIT])
                        if area==100 and profile=='flat' and rule=='net' and label in ('mean','decade'):
                            for k,t in enumerate(checks):
                                detail.append([name,label,2018+k//12,k%12+1,c/UNIT,*[v/UNIT for v in t]])
    export('replay-tests','station area_m2 profile order design capacity_l opening_2018_l met_months unmet_l spilled_l end_l',result)
    export('replay-ledger','station design year month capacity_l opening_l in_l request_l served_l unmet_l spilled_l end_l',detail)


if __name__=='__main__':
    build()

FILES=[
 ('inputs','816 months'),('audit','Source checks'),('tests','396 test cases'),
 ('ledger','Default ledgers'),('gaps','Dry spell bounds'),('sources','Alternate values'),
 ('sensitivity','72 comparisons')]


def render():
    def option(value,selected):
        return '<option'+(' selected' if value==selected else '')+'>'+escape(str(value))+'</option>'
    series,_,_=stations()
    notes={
        'Agadez':'October 2021 has two reported rain days and a dash for the amount. Try E92.',
        'Niamey':'For 2020 we use the months, which add to the annual series. The monthly table footer disagrees.',
        "N'Guigmi":'The 2019 row conflicts with both printed totals. Compare the 2020 timing using E90 and E91.',
        'Maradi aéroport':'In 2018 and 2019 the sums of monthly amounts differ slightly from the annual totals.'
    }
    assert set(series)==set(notes)
    data={'notes':notes,'series':series,'alternatives':substitutions()}
    doc=(ROOT/'templates/replay.html').read_text(encoding='utf-8')
    doc=doc.replace('@STATIONS@',''.join(option(n,"N'Guigmi") for n in series))
    doc=doc.replace('@YEARS@',''.join(option(n,2020) for n in range(2008,2025)))
    doc=doc.replace('@LINKS@',''.join(f'<a class="under" href="data/replay-{k}.csv" download>{t} ↓</a>' for k,t in FILES))
    return doc.replace('@DATA@',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))
