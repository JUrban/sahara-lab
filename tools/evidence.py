"""Annotated register of the numbered guide sources and their actual use."""
import csv
import json
from collections import Counter
from html import escape
from urllib.parse import urlparse

from lxml import html

from manuscript import DOCS, ROOT, TEMPLATES
from make import pages, refs

ACCESS = {
    'text': 'Relevant text',
    'partial': 'Partial text',
    'abstract': 'Summary or abstract',
    'indirect': 'Secondary account',
    'unverified': 'Unverified',
}
KEYS = {'n', 'locator', 'claim', 'finding', 'limit', 'access', 'alternate', 'alternate_label'}


def read():
    notes = []
    for path in sorted((ROOT/'audit').glob('*.json')):
        notes.extend(json.loads(path.read_text(encoding='utf-8')))
    if [r['n'] for r in notes] != [r['n'] for r in refs] or len(notes) != 85:
        raise ValueError('Expected all 85 numbered guide references once in order')
    contents = [html.fromstring(doc) for doc in pages]
    for r, source in zip(notes, refs):
        n = r['n']
        assert set(r) == KEYS and r['access'] in ACCESS, n
        assert all(isinstance(r[k],str) and r[k].strip() for k in KEYS-{'n','alternate','alternate_label'}), n
        assert bool(r['alternate']) == bool(r['alternate_label']), n
        for url in [source['url'], r['alternate']]:
            assert not url or (urlparse(url).scheme=='https' and urlparse(url).netloc), (n,url)
        r.update(title=source['t'], url=source['url'])
        link = f'//a[@href="#r{n}"]'
        hits=[i for i, page in enumerate(contents,1) if page.xpath(link)]
        direct = {}
        for i in hits:
            for card in contents[i-1].xpath('//article[@class="idea"]'):
                if card.xpath('.//span[@class="origin"]'+link):
                    direct[int(card.get('id')[1:])] = card.xpath('.//span[@class="origin"]')[0].text.strip()
        assert hits, n
        r.update(pages=hits, cards=direct)
    return notes


def entry(r):
    n, access = r['n'], r['access']
    code = 'source-'+str(n)
    cited = " · ".join(f'<a href="explorer.html#p{p}">{p}</a>' for p in r['pages'])
    basis = " · ".join(f'<a href="explorer.html#i{i}">{i:02} {v}</a>' for i,v in r['cards'].items())
    alternate = ''
    if r['alternate']:
        alternate = f"""<a href="{escape(r['alternate'])}">{escape(r['alternate_label'])} ↗</a>"""
    return f"""<article class="audit" id="{code}" data-n="{n}" data-access="{access}" data-pages="{' '.join(map(str,r['pages']))}" data-cards="{' '.join(map(str,r['cards']))}">
  <div><p class="eyebrow"><a href="#{code}">Source {n:02}</a> &nbsp;·&nbsp; {ACCESS[access]}</p>
  <h2>{escape(r['title'])}</h2>
  <p class="locator">{escape(r['locator'])}</p>
  <div class="audit-source"><a href="{escape(r['url'])}">Open guide source ↗</a>{alternate}</div>
  </div>
  <div>
   <h3>{escape(r['claim'])}</h3>
   <p>{escape(r['finding'])}</p>
   <p class="caution">{escape(r['limit'])}</p>
   <div class="related">Guide pages &nbsp; {cited}<br>Card citations &nbsp; {basis or 'Page background only'}</div>
  </div></article>"""


def render():
    notes = read()
    folder = DOCS/'data'
    folder.mkdir(exist_ok=True)
    columns = 'n title url access locator claim finding limit pages cards alternate_label alternate'.split()
    with (folder/'guide-evidence.csv').open('w',encoding='utf-8',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for r in notes:
            writer.writerow(dict(r, pages=' | '.join(map(str,r['pages'])),
                                 cards=' | '.join(f'{i:02} {v}' for i,v in r['cards'].items())))
    counts = Counter(n['access'] for n in notes)
    filters = ''.join(f'<option value="{key}">{label} ({counts[key]})</option>'
                      for key,label in ACCESS.items() if counts[key])
    overview = ' · '.join(f'{counts[k]} {label.lower()}' for k,label in ACCESS.items() if counts[k])
    records = '\n'.join(map(entry, notes))
    tpl = (TEMPLATES/'evidence.html').read_text(encoding='utf-8')
    return tpl.replace('@FILTERS@',filters).replace('@OVERVIEW@',overview).replace('@ENTRIES@',records)

