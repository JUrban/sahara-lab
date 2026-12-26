"""Offline release checks. These do not assert availability of third-party sites."""
from pathlib import Path
import csv
import json
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit, parse_qs

from lxml import html
import fitz
from fontTools.ttLib import TTFont

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
from manuscript import ASSETS, Book, CITE, DOCS, PDF, ROOT, ideas
from figures import FIGURES, insert_studies
from research_pdf import print_text

DRAFT = '--draft' in sys.argv
book = Book(DRAFT)
insert_studies(book)


def plain(t):
    return "".join(x.lower() for x in unicodedata.normalize("NFKD",print_text(t)) if x.isalnum())


def validate_typography():
    full=" ".join(c.plain() for c in book.chapters)+json.dumps([FIGURES,book.refs],ensure_ascii=False)
    headings=" ".join(c.title+" "+" ".join(b.text for b in c.blocks if b.kind=="h2") for c in book.chapters)
    headings+=" ".join(f["title"] for f in FIGURES.values())
    urls=" ".join(r["url"] for r in book.refs.values())
    for name,s in [('DMSans_400',full),('DMSans_700',full),('Fraunces',headings),('DMMono',urls)]:
        path=next(ASSETS.glob("fonts/*/"+name+"*.ttf"))
        with TTFont(path) as font:
            missing={c for c in print_text(s) if not c.isspace() and ord(c) not in font.getBestCmap()}
            assert not missing,(name,missing)
        assert path.with_name("OFL.txt").is_file()
    print('Research text, chart and source glyph coverage passed.')


def validate_web():
    assert (DOCS/'.nojekyll').is_file()
    docs={p:html.fromstring(p.read_text(encoding="utf-8")) for p in DOCS.rglob('*.html')}
    codes=re.search(r"const codes=(\[.*?\]);",(ROOT/'guide/app.js').read_text(encoding="utf-8"))[1]
    codes=json.loads(codes.replace("'",'"'))
    targets={}
    for path,dom in docs.items():
        ids=dom.xpath('//*[@id]/@id')
        assert len(set(ids))==len(ids),path
        assert dom.get("lang")=="en"
        assert len(dom.xpath("//head/title"))==1
        assert dom.xpath('//meta[@name="viewport"]')
        assert not dom.xpath('//img[not(@alt)]')
        assert not dom.xpath('//a[not(@href)]')
        assert not re.search(r'@[A-Z]{3,}@',dom.text_content())
        targets[path]=set(ids)
    count=0
    def validate(u,path,asset=False):
        nonlocal count
        if u.startswith("data:"):
            assert asset
            return
        loc=urlsplit(u)
        if loc.netloc:
            assert loc.scheme=='https' and not asset,(path,u)
            return
        assert not loc.scheme and not u.startswith('/'),(path,u)
        p=(path.parent/unquote(loc.path)).resolve() if loc.path else path
        assert p.is_relative_to(DOCS) and p.is_file(),(path,u)
        if loc.fragment and p.suffix=='.html':
            assert unquote(loc.fragment) in targets[p],(path,u)
        if loc.query:
            params=parse_qs(loc.query)
            if p.name=='field.html':
                assert params=={'idea':[path.stem]} and path.stem in book.studies,(p,u)
            else:
                assert p.name=='explorer.html' and params['calc'][0] in codes,(p,u)
        count+=1
    for p,d in docs.items():
        for u in d.xpath('//a/@href'):
            validate(u,p)
        for u in d.xpath('//*[@src]/@src|//link/@href'):
            validate(u,p,True)
        for u in d.xpath('//label/@for'):
            assert u in targets[p],(p,u)
    for path in DOCS.rglob("*.css"):
        for u in re.findall(r'url\(([^)]+)\)',path.read_text(encoding='utf-8')):
            validate(u.strip('"\''),path,True)
    reading=docs[DOCS/'research.html']
    assert len(reading.xpath('//article[@class="chapter"]'))==len(book.chapters)
    if not DRAFT:
        assert set(FIGURES)==set(book.by_num)
    for c in book.chapters:
        page=reading.get_element_by_id(c.anchor)
        assert page.xpath('./h2')[0].text_content()==c.title
        text=plain(page.text_content())
        for b in c.blocks:
            assert plain(b.plain()) in text,(c.num,b.plain()[:80])
        if c.num in FIGURES:
            fig=FIGURES[c.num]
            assert set(CITE.findall(fig["note"]))<=set(c.cite)
            assert plain(fig["note"]) in text
        for link in page.xpath('.//a[@class="cite"]'):
            assert link.get('href')=='#ref-'+link.text_content().strip('[]')
    for rid,r in book.refs.items():
        ref=reading.get_element_by_id('ref-'+rid)
        assert ref.xpath('h3/a/@href')==[r['url']]
        assert ref.xpath('small/a/@href')==['#'+c.anchor for c in book.used[rid]]
    print(f'{len(docs)} HTML files, {count:,} local links, {len(targets[DOCS/"research.html"]):,} research targets verified.')


def validate_csv():
    for path in DOCS.rglob("*.csv"):
        with path.open(encoding="utf-8-sig",newline="") as f:
            data=list(csv.reader(f))
        assert len(set(data[0]))==len(data[0])
        assert all(len(r)==len(data[0]) for r in data),path
        # Treat signed numeric cells as numbers. Do not silently export spreadsheet formulas.
        for r in data:
            for v in r:
                if v.strip().startswith(('=', '+', '-', '@')):
                    try:
                        float(v.strip())
                    except ValueError as exc:
                        raise ValueError((path, v[:80])) from exc
    def read(name):
        with (DOCS/'data'/name).open(encoding='utf-8-sig',newline='') as f:
            return list(csv.DictReader(f))
    refs=read("references.csv")
    assert len(refs)==len(book.refs)
    for r in refs:
        key=r['id']
        assert r.pop('chapters')==" ".join(c.num for c in book.used[key])
        assert r==book.refs[key],r
    cards=read("proposals.csv")
    assert len(cards)==len(ideas)
    for n,item in enumerate(ideas,1):
        row=cards[n-1]
        assert int(row['proposal'])==item['n'] and row['title']==item['t'] and row["cost_band"]==item["cost"]
        assert row['proposal_text']==item['d'] and row['test_or_stop']==item['c'] and row['status']==item['stage']
    print('CSV shapes, references, proposal fields and identifiers passed.')


def validate_pdf():
    f=fitz.open(PDF)
    assert f.metadata["author"]=="ChatGPT"
    top=[x[2]-1 for x in f.get_toc() if x[0]==1]
    sub=[(x[1][:2],x[2]-1) for x in f.get_toc() if x[0]==2]
    assert len(top)==len(book.chapters)+3 and top[:2]==[0,1] and sorted(set(top))==top
    assert [a[0] for a in sub]==[b.number for c in book.chapters for b in c.blocks if b.number]
    links=[]; pages=[]; citations=[]; keys={}; short=[]
    for i,page in enumerate(f):
        spans=[s for b in page.get_text('dict',flags=0)['blocks'] if b['type']==0
               for line in b['lines'] for s in line['spans'] if s['text'].strip()]
        assert spans
        local=page.get_links()
        for row in local:
            if row["kind"]==fitz.LINK_URI:
                assert row["uri"].startswith("https://")
            else:
                assert row["kind"]==fitz.LINK_GOTO and 0<=row["page"]<len(f),(i+1,row)
        if i:
            footer=[r['page'] for r in local if r['from'].y0>800]
            assert footer==[1,top[-1]],(i+1,footer)
        links.append(local)
        page_text=[]
        for s in spans:
            x,y,r,b=s['bbox']
            v=s['text'].strip()
            assert 0<=x<r<=page.rect.width and 0<=y<b<=page.rect.height,(i+1,v)
            assert '�' not in v and '\x00' not in v,(i+1,v)
            if y>45 and b<800:
                page_text.append(v)
            if i>=top[-1] and abs(s['size']-10.6)<.05 and re.fullmatch(r"[A-Z]\d{2,3}",v) and "Mono" in s["font"]:
                assert v not in keys and v in book.refs,(i+1,v)
                keys[v]=i
            if top[2]<=i<top[-1] and "Mono" in s["font"]:
                for rid in CITE.findall(v):
                    if rid in book.refs:
                        # The link rectangle covers the face, not the font's full descent.
                        dest=[q['page'] for q in local if 'page' in q and
                              q['from'].intersects(fitz.Rect(x,y+3,r,b-2))]
                        citations.append((rid,i,dest))
        pages.append(" ".join(page_text))
        if i and len(pages[-1].split())<80:
            short.append((i+1,len(pages[-1].split())))
    assert list(keys)==list(book.refs)
    for rid,i,dest in citations:
        assert keys[rid] in dest,(rid,i+1,dest,keys[rid]+1)
    assert len(citations)>=sum(len(CITE.findall(c.plain())) for c in book.chapters)
    addresses={item['uri'] for row in links for item in row if "uri" in item}
    expected={r['url'] for r in book.refs.values()}
    assert addresses==expected,(addresses-expected,expected-addresses)
    for rid,num in keys.items():
        record=book.refs[rid]
        assert record["url"] in {q.get("uri") for q in links[num]}
        for k in ("author","title","note"):
            assert plain(record[k]) in plain(pages[num]),(num+1,rid,k)
    toc_links=[r["page"] for row in links[1:top[2]] for r in row if r["from"].y0<800]
    assert toc_links==top[2:]
    for j,(num,i) in enumerate(sub):
        assert ("proposal" if j<72 else "study")+num in plain(pages[i]),(num,i)
    for c,i,end in zip(book.chapters,top[2:-1],top[3:]):
        s=plain(" ".join(pages[i:end]))
        assert plain(c.title) in s
        if c.num in FIGURES:
            assert plain(FIGURES[c.num]["note"]) in s
        for b in c.blocks:
            parts=[cell for row in b.rows for cell in row] if b.rows else [b.text]
            for part in parts:
                assert plain(part) in s,(c.num,i+1,b.kind,part[:135])
    print(f'{len(f)} research pages, {sum(map(len,links)):,} links, {len(citations):,} citation destinations and text parity verified.')
    if short:
        print("Review short pages (page, words):",short)
    f.close()



if __name__=="__main__":
    validate_typography()
    validate_web()
    validate_csv()
    validate_pdf()
