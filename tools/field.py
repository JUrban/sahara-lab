"""Permalinks, decision notebook, bibliography and water scenario selector."""
import json,re
from html import escape as h
from manuscript import DOCS, ROOT, ideas, costs
from experiments import ROUTES, GRID, cells

QUESTIONS = [
    ('Who needs this service?', 'Record the decision and the people affected, including seasonal and downstream users.'),
    ('What should remain undisturbed?', 'Name the existing habitat, use or passage and any limit on access.'),
    ('Who can agree or refuse?', 'Identify the decision process, how to hear objections and who can stop the work.'),
    ('What happens today?', 'Choose an observable baseline with units, dates and the original denominator.'),
    ('What is the alternative?', 'Keep a comparable location or period and an option without construction.'),
    ('Which measurement would change the decision?', 'Define an outcome, comparison and smallest useful improvement.'),
    ('Where is the water already going?', 'Trace prior claims and the worst delivery period. Record changes in return flows.'),
    ('What could move out of sight?', 'Check the far end of the network, absent users, failed plants and displaced demand.'),
    ('What would it cost locally?', 'Price labour, permissions, operation, monitoring and a safe exit separately.'),
    ('What could go wrong?', 'Record safety, salts, biodiversity, invasive species, exclusion and the stop rule.'),
    ('How will we check the result?', 'State who measures, when, the uncertainty and how missed observations will be handled.'),
    ('What happens next?', 'Write the decision, review date and evidence that would reverse it. Agree how findings will be returned.')]
def evidence(book):
    records=[]
    for key,r in book.refs.items():
        record=dict(id=key,type='document',title=r['title'],author=[dict(literal=r['author'])],
                    URL=r['url'],note=r['note'])
        if r['year'].isdigit() and len(r['year'])==4:
            record['issued']={'date-parts':[[int(r['year'])]]}
        else: record['issued']={'literal':r['year']}
        records.append(record)
    (DOCS/'data/references.csl.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')

def pairs(book,page):
    out=DOCS/'ideas'
    out.mkdir(exist_ok=True)
    links=[]
    seen=[]
    def emit(target,title,body):
        markup=page(title+' | Sahara Lab',title,body,[],'permalink')
        markup=re.sub(r'((?:href|src)=")(?!#|https:)',r'\1../',markup)
        (out/target).write_text(markup,encoding='utf-8')
    for line in (ROOT/'data/comparisons.txt').read_text(encoding='utf-8').splitlines():
        ids,question=line.split('|')
        a,b=map(int,ids.split())
        seen.extend([a,b])
        opts=''
        for i,j in [(a,b),(b,a)]:
            k=f'{i:02}';d=ideas[i-1];other=ideas[j-1];s=book.studies[k]
            opts+=f'<a href="ideas/{k}.html"><b>{k}</b> {h(d["t"])} →</a>'
            refs=' '.join(f'<a href="research.html#ref-{r}">[{r}]</a>' for r in s.refs)
            rows=''.join(f'<tr><th scope="row">{h(t["item"])}</th><td>{t["quantity"]}</td><td>{t["rate_usd"]:,}</td><td>{t["subtotal_usd"]:,}</td></tr>' for t in s.lines)
            emit(k+'.html',d['t'],f"""<main class="wrap focus" id="main">
            <div class="eyebrow">Proposal {k} / {h(d['stage'])} / Class {d['cost']} · {h(costs[ord(d['cost'])-65])}</div>
            <h1>{h(d['t'])}</h1><p class="lead">{h(d['d'])}</p>
            <p><strong>Before expanding</strong> · {h(d['c'])}</p>
            <div class="actions"><a class="btn primary" href="research.html#idea-{k}">Read the evidence ↗</a>
            <a class="under" href="field.html?idea={k}#sheet">Start a field record ↗</a></div>
            <div class="panel"><div class="eyebrow">Proposed study / Illustrative costs</div><h2>{h(s.title)}</h2>
            <div class="scrollable" tabindex="0" role="region" aria-label="Study costs"><table><thead><tr><th>Item</th><th>Units</th><th>USD each</th><th>USD</th></tr></thead><tbody>{rows}</tbody></table></div>
            <p>These assumptions total <b>${s.total:,}</b> for the study alone. The programme cost class above covers a different scope.</p>
            <div class="actions"><a class="btn primary" href="studies.html#cost-{k}">Adjust costs ↗</a>
            <a class="under" href="research.html#study-{k}">Study method ↗</a></div><p>Study sources &nbsp; {refs}</p></div>
            <div class="eyebrow">Compare the alternative</div><h2>{h(question)}</h2>
            <div class="actions"><a class="btn primary" href="ideas/{j:02}.html">{h(other['t'])} →</a><a class="under" href="ideas/index.html">All 36 questions</a></div></main>""")
        links.append(f'<article class="choice"><h2>{h(question)}</h2>{opts}</article>')
    assert sorted(seen)==list(range(1,73))
    emit('index.html','Compare the 72 ideas',f"""<main id="main" class="wrap focus"><p class="eyebrow">72 ideas / 36 questions</p>
        <h1>Which would you try first?</h1><p class="lead">Compare two approaches, inspect their study costs and follow the evidence back to the research book.</p><div class="choices">{''.join(links)}</div></main>""")


def notebook(book):
    choices=''.join(f'<option value="{i["n"]:02}">{i["n"]:02} · {h(i["t"])}</option>' for i in ideas)
    prompts=''.join(f'<div class="prompt"><label for="q{i}"><b>{i:02} &nbsp; {h(t)}</b><span>{h(s)}</span></label><textarea rows="4" maxlength="4000" id="q{i}"></textarea><p class="paper"></p></div>' for i,(t,s) in enumerate(QUESTIONS,1))
    packs=''
    for i,(title,nums) in enumerate(ROUTES):
        total=sum(book.studies[f'{n:02}'].total for n in nums)
        links=''.join(f'<a href="studies.html#cost-{n:02}">{n:02} · {h(ideas[n-1]["t"])}</a>' for n in nums)
        packs+=f'<article class="choice"><div class="eyebrow">{chr(65+i)} / USD {total:,}</div><h2>{h(title)}</h2>{links}</article>'
    return f"""<main class="wrap focus" id="main"><div class="eyebrow">From proposal to study</div>
    <h1>Field notebook</h1><p class="lead">Choose a proposal and record the evidence that would change your mind. <a href="research.html#ch-78">Read a worked example about shade.</a></p>
    <p>Use a site code. Keep names, sensitive locations and private agreements off this sheet. Nothing is sent to a server by the notebook. Download a copy before leaving the page. A shared computer may keep downloads.</p>
    <form id="sheet" class="panel" autocomplete="off">
    <p><label for="which">Proposal</label><select id="which">{choices}</select></p>
    <div class="actions"><a id="proposal" class="under" href="ideas/01.html">Proposal and costs ↗</a>
    <button id="save" type="button" class="btn primary">Save JSON</button><button type="button" class="btn outline" id="print">Print sheet</button>
    <label class="under" for="restore">Open saved JSON</label><input id="restore" type="file" accept=".json,application/json"></div>
    <p id="status" role="status"></p><noscript>Choose a proposal manually. Use your browser to print a blank sheet. Enable JavaScript for file controls.</noscript>{prompts}</form>
    <section id="packages"><div class="eyebrow">Illustrative budgets / A–H</div><h2>Eight ways to start</h2>
    <p>Each package adds three initial study bills at their original prices. Open any study to try local prices. Changes in the study ledger do not replace the baseline costs here.</p>
    <div class="actions"><a class="under" href="research.html#ch-77">Read the budget analysis</a><a href="data/portfolios.csv" class="under" download>All 255 combinations ↓</a></div>
    <div class="choices">{packs}</div></section></main>"""

def water():
    fields=['Hectares per grove','Output available (%)','Treatment categories','Delivery efficiency (%)','Gross m³/ha per year','Peak demand (% of mean)','Source flow (% of mean)']
    grades={'PST':'All categories','ST':'Secondary and tertiary','T':'Tertiary only'}
    inputs=''
    for i,(name,values,selected) in enumerate(zip(fields,GRID,[25,10,'PST',75,15000,150,50])):
        opts=''.join(f'<option value="{v}" {"selected" if v==selected else ""}>{grades.get(v,v)}</option>' for v in values)
        inputs+=f'<div><label for="w{i}">{name}</label><select id="w{i}">{opts}</select></div>'
    return f"""<main class="wrap focus" id="main"><p class="eyebrow">Egypt / 2023–24 / CAPMAS</p>
    <h1>What can 518 stations supply?</h1><p class="lead">Test one hypothetical grove per station. The published data give totals for 73 groups. Each group admits many possible distributions among its stations.</p>
    <form class="panel" id="flow"><div class="choices">{inputs}</div><div class="result" aria-live="polite">
    <p class="eyebrow">Possible count above or at the volume threshold</p><h2 id="countRange">16–162 of 518 stations</h2>
    <p id="threshold">15 million m³ per year at the source.</p><p id="equal">An equal split within each group gives 46.</p></div>
    <button class="btn outline" type="reset">Reset example</button></form>
    <noscript>These results describe the original settings. Enable JavaScript to change the example or use the CSV below.</noscript>
    <h2>Why an interval?</h2><p>Divide each group total by the threshold and round down, capped at its station count. This gives the maximum possible count. If the group mean clears the threshold at least one must qualify. Otherwise an equal division could leave every station below it.</p>
    <p>The threshold expresses a peak rate as an annual equivalent. All eligible stations face the same assumed conditions. Quality, prior claims, location and operating schedules still require verification. The number of authorised sites could be zero.</p>
    <div class="actions"><a class="btn primary" href="research.html#ch-73">Read the method ↗</a><a class="under" href="research.html#ch-74">Stress test ↗</a><a class="under" href="data/egypt.csv" download>73 groups ↓</a><a class="under" href="data/water-bounds.csv" download>1,152 cases ↓</a></div>
    <script type="application/json" id="cells">{json.dumps(cells())}</script></main>"""

def build(book,page):
    evidence(book)
    pairs(book,page)
    for name,title,body in [('field','Field notebook',notebook(book)),('water','Egyptian treatment stations',water())]:
        (DOCS/(name+'.html')).write_text(page(title+' | Sahara Lab',title,body,[name],name),encoding='utf-8')

