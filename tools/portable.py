"""Generate single-file reading copies. Run after building the full site."""
from base64 import b64encode
from pathlib import Path
import re
import shutil
import subprocess
import sys
from lxml import html

DOCS=Path(__file__).resolve().parents[1]/'docs'
MIMES={'.ttf':'font/ttf','.svg':'image/svg+xml','.jpg':'image/jpeg','.csv':'text/csv;charset=utf-8'}

def uri(path):
    assert path.resolve().is_relative_to(DOCS)
    return 'data:'+MIMES[path.suffix]+';base64,'+b64encode(path.read_bytes()).decode('ascii')

def portable(name,folder,target):
    root=html.fromstring((DOCS/name).read_text(encoding="utf-8"))
    # Website choices that require sibling pages are left in the full ZIP only.
    for a in list(root.xpath('//a[@href]')):
        link=a.get('href')
        if link.startswith(('#','https:')):continue
        if link.startswith(name+'#'):
            a.set('href',link[len(name):])
        elif a.get('class')=='brand':
            a.set('href','#p1' if name=='explorer.html' else '#main')
        elif link.endswith('references.csv') or link.endswith('avdat-comparison.csv') or link.endswith('gum.csv') or link.endswith('power.csv'):
            a.set('href',uri(DOCS/link));a.set('download',Path(link).name)
        else:
            a.drop_tree()
    for div in root.xpath('//div[@class="auditlink" or @class="actions"]'):
        if not len(div):div.drop_tree()
    for s in root.xpath('//script[@src]'):
        path=DOCS/s.get('src');assert path.name=='read.js'
        s.getparent().remove(s);s.attrib.clear()
        s.text=path.read_text(encoding='utf-8')
        root.find("body").append(s)
    for link in root.xpath('//link[@rel="stylesheet"]'):
        css=DOCS/link.get('href')
        link.tag='style';link.attrib.clear()
        css_text=re.sub(r'url\(([^)]+)\)',lambda m:'url('+uri(css.parent/m[1].strip('"\''))+')',css.read_text(encoding='utf-8'))
        for notice in sorted((DOCS/'assets/fonts').glob('*/OFL.txt')):
            css_text+='\n/* '+notice.read_text(encoding='utf-8').replace('*/','* /')+' */'
        link.text=css_text
    for node in root.xpath('//link[@href]|//img[@src]'):
        attr='href' if node.tag=='link' else 'src'
        if not node.get(attr).startswith('data:'):node.set(attr,uri(DOCS/node.get(attr)))
    if name=='research.html':
        links=root.xpath('//header//nav')[0]
        links.clear()
        links.set('aria-label','Reading shortcuts')
        for title,link in [('Contents','#contents'),('Decisions','#ch-79'),('Sources','#sources')]:
            a=html.Element('a',href=link);a.text=title;links.append(a)
        foot=root.xpath('//footer//div')[0]
        for a in foot.xpath('a'):foot.remove(a)
        a=html.Element('a',href='#main');a.text='Back to top ↑';foot.append(a)
        note=root.xpath('//div[@class="readhead"]/p[@class="note"]')[0]
        note.text='Portable edition. Source links open online. The full site includes the calculators, field notebook, data tables and guide. '+note.text
    filename=folder/target
    filename.write_bytes(html.tostring(root,encoding='utf-8',method='html',doctype='<!doctype html>'))
    result=html.fromstring(filename.read_text(encoding='utf-8'))
    ids=set(result.xpath('//*[@id]/@id'))
    for u in result.xpath('//@href|//@src'):
        assert u.startswith(("data:","https:")) or (u.startswith('#') and u[1:] in ids),u[:100]
    for script in result.xpath('//script'):
        subprocess.run(['node','--check'],input=script.text,text=True,check=True)
    for cls,num in [('chapter',80 if name=='research.html' else 0),('idea',72 if name=='explorer.html' else 0)]:
        assert len(result.xpath(f'//article[@class="{cls}"]'))==num
    assert len(result.xpath('//script'))==1
    print('Validated portable assets, script syntax and navigation for',filename.name)

def run(folder):
    folder=folder.resolve()
    assert folder!=DOCS and DOCS not in folder.parents
    folder.mkdir(exist_ok=True,parents=True)
    portable('research.html',folder,'Sahara-Lab-Research.html')
    portable('explorer.html',folder,'Sahara-Explorer.html')
    for f in ('Sahara-Lab-Research.pdf','Sahara-Field-Guide.pdf'):
        shutil.copyfile(DOCS/f,folder/f)
if __name__=='__main__':run(Path(sys.argv[1]))
