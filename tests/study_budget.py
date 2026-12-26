"""Match every price line in HTML, research Markdown, line items and edited export."""
from pathlib import Path
import csv
import json
import subprocess
import sys

from lxml import html

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from manuscript import Book,DOCS

draft="--draft" in sys.argv
book=Book(draft)
doc=html.fromstring((DOCS/'studies.html').read_text(encoding="utf-8"))
cards=doc.xpath('//details[@class="estimate"]')
if not draft:
    assert len(cards)==len(book.studies)==72
    assert len(doc.xpath('//*[@id="studyGroup"]/option'))==13
out=[]
with (DOCS/'data/study-items.csv').open(encoding='utf-8-sig',newline='') as stream:
    items=list(csv.DictReader(stream))
with (DOCS/'data/studies.csv').open(encoding='utf-8-sig',newline='') as stream:
    studies={int(x['proposal']):x for x in csv.DictReader(stream)}
for card in cards:
    n=card.get('id').split('-')[1]
    rows=[]
    total=0
    lines=[r for r in items if int(r['proposal'])==int(n)]
    assert len(lines)==len(card.xpath('.//tbody/tr'))
    for tr,d in zip(card.xpath('.//tbody/tr'),lines):
        a,b,c,e=[v.text_content().replace(',','') for v in tr]
        v=tr[0].text_content()
        assert v==d['item'] and not v.strip().startswith(('+','-','@','=')),v
        assert b==d['quantity']==tr[1].get('data-qty') and c==d['rate_usd']==tr[2].get('data-price')
        assert int(b)*int(c)==int(e)==int(d['subtotal_usd'])
        assert int(b)<=1_000_000 and int(c)<=1_000_000
        rows.append(dict(label=v,quantity=b,price=c))
        total+=int(e)
    assert sum(1 for link in card.xpath('.//a/@href') if link=='research.html#study-'+n)==1
    assert int(studies[int(n)]['illustrative_study_usd'])==total==int(card.get('data-total'))
    assert book.studies[n].total==total and n==book.studies[n].num
    assert card.xpath('.//td[@class="sum"]')[0].text_content()==f"${total:,}"
    out.append(dict(number=n,total=total,rows=rows))
assert sum(len(r['rows']) for r in out)==len(items) and len(out)==len(studies)
scratch=ROOT/'tmp'/'study-test.json'
scratch.parent.mkdir(exist_ok=True)
scratch.write_text(json.dumps(out),encoding="utf-8")
subprocess.run(['node',ROOT/'tests/studies.cjs',scratch],check=True)

