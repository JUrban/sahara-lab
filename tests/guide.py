from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'guide'))
from make import *
scratch=ROOT/'tmp'/'guide-check'
scratch.mkdir(exist_ok=True,parents=True)
from lxml import html as lh
import fitz,subprocess
root=lh.fromstring(html.read_bytes().decode());ids=root.xpath('//*[@id]/@id');hrefs=root.xpath('//a/@href')
assert len(ids)==len(set(ids))
assert not [x for x in hrefs if x.startswith("#") and x[1:] not in ids]
assert len(root.xpath('//article[@class="idea"]'))==72
assert len(set(x for x in hrefs if x.startswith('https')))==85
assert [x for x in hrefs if x.startswith('https')]==[r['url'] for r in refs]
assert len(set(re.findall('href="#r(\\d+)"',''.join(pages))))==85
(scratch/'fixtures.json').write_text(json.dumps([{'group':str(a//6),'text':item.text_content(),'query':item.get('data-query'),'stage':item.get('data-stage'),'cost':item.get('data-cost'),'intro':item.getparent().getparent()[0].text_content()} for a,item in enumerate(root.xpath('//article[@class="idea"]'))]))
(scratch/'built.js').write_text(root.xpath('//script')[0].text)
subprocess.run(['node',ROOT/'tests/explorer.cjs',scratch],check=True)
d=fitz.open(pdf);assert len(d)==len(d.get_toc())==48
allinks=[l for p in d for l in p.get_links()]
assert set(r['url'] for r in refs)==set(x['uri'] for x in allinks if 'uri' in x)
print('Verified',len(allinks),'links and',len(ids),'HTML targets.')
for j,page in enumerate(d):
 spans=[s for b in page.get_text('dict',flags=0)['blocks'] if b['type']==0 for l in b['lines'] for s in l['spans'] if s['text'].strip()]
 for s in spans:
  x,y,r,b=s['bbox']
  assert x>=.5 and r<=page.rect.width-.5 and y>=.5 and b<=page.rect.height-.5, (j+1,s['text'])
  assert not ('�' in s['text'])
 if j!=0: assert f'{j+1:02d}' in page.get_text()
 plain=lambda x:''.join(re.findall('[0-9a-z]+',x.lower()))
 pp=plain(page.get_text())
 h=lh.fromstring(pages[j])
 for elem in h.xpath('//article/h3|//article/p|//h2|//td|//p[not(@class)]'):
  if elem.tag=='h3' and j<17:
   assert plain(elem.text) in pp,(j+1,elem.text)
   continue
  if plain(elem.text_content()) not in pp:
   raise ValueError((j+1,elem.text_content()[:45]))
print(sum(len(p.get_text().split()) for p in d),'words in PDF including headings and annotations.')


for j in range(72):
 t=root.xpath(f'//article[@id="i{j+1}"]')[0]
 assert ' '.join(t.xpath('.//span[@class="origin"]')[0].text_content().split())
 assert t.get('data-query')
 assert t.get('data-cost')==ideas[j]['cost']
 assert plain(t.xpath('.//span[@class="origin"]')[0].text_content()) in plain(d[5+j//6].get_text()),j+1
print('All 72 cards have provenance and consistent text across the PDF and explorer.')
for k in (18,21,24,28,30,31,33,35,38,39,40,41,42,43):
 pp=plain(d[k-1].get_text())
 for t in lh.fromstring(pages[k-1]).xpath('//div[@class="row"]/div|//div[@class="ochre"]|//div[@class="highlight"]|//div[@class="box"]'):
  if not t.xpath('.//div[@class="bar"]'):assert plain(t.text_content()) in pp,(k,t.text_content())
assert d.metadata['author']=='ChatGPT'
assert len({u['page'] for u in allinks if u['kind']==1 and u['page'] in (43,44,45,46,47)})==5
print(html.stat().st_size,pdf.stat().st_size)
def destination(lk):
 if lk['kind']==2:return None
 match=re.search(r'/Dest\s*\[\s*(\d+) 0 R',d.xref_object(lk['xref']))
 assert match,lk
 return refPage[int(match.group(1))]
refPage={page.xref:page.number+1 for page in d}
for n,buf in enumerate(pages,1):
 targets=[destination(lk) for lk in d[n-1].get_links()]
 for h in lh.fromstring(buf).xpath('//a/@href'):
  if h.startswith('#p'): assert int(h[2:]) in targets,(n,h)
  if h.startswith('#r'): assert (int(h[2:])-1)//17+44 in targets,(n,h)
assert all(0<=int(x)<=11 for x in root.xpath('//*[@data-calc]/@data-calc'))
assert len(root.xpath('//figure[@class="ratio"]//rect'))==27
assert all(l.startswith(('https://','#','research.html','evidence.html','studies.html','index.html','Sahara-Field-Guide.pdf')) for l in hrefs)
assert [l for l in hrefs if 'research.html#idea-' in l]==[f'research.html#idea-{i:02d}' for i in range(1,73)]
assert not root.xpath('//script[@src]|//img[not(starts-with(@src,"data:"))]|//link[@href]')
assert [l for l in hrefs if 'evidence.html#source-' in l]==[f'evidence.html#source-{i}' for i in range(1,86)]
print('References, internal navigation and offline assets verified.')
