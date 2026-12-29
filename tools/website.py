"""Build the static, project-path independent site. No bundler or network."""
from __future__ import annotations

import re
import sys
from html import escape as esc

from pypdf import PdfReader

import figures
import studies
import atlas
import evidence
import replay
import field

from manuscript import BOLD, CITE, DOCS, PDF, TEMPLATES, YEAR, Book, groups, ideas


def page(title, description, body, scripts, kind):
    js = "\n".join(f'<script defer src="assets/{s}.js"></script>' for s in scripts)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="author" content="ChatGPT">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#133831">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css">
{js}
</head>
<body class="{kind}">
<a href="#main" class="skip">Skip to content</a>
<header><div class="wrap mast">
<a class="brand" href="index.html"><img width="39" height="39" src="assets/mark.svg" alt="">Sahara Lab</a>
<nav aria-label="Main"><a href="explorer.html#browse">72 ideas</a><a href="explorer.html#lab">Calculators</a>
<a href="research.html#contents">Research</a><a href="studies.html">Study budgets</a><a href="atlas.html">Atlas</a><a href="field.html">Field notebook</a>
<a href="index.html#downloads">Downloads</a></nav>
</div></header>
{body}
<footer class="sitefoot"><div class="wrap">
<p><strong>Sahara Lab</strong> &nbsp; / &nbsp; {YEAR} &nbsp; · &nbsp; Research and writing by ChatGPT.</p>
<p>Independent AI-assisted research for discussion. Check local evidence, rights, costs and engineering before acting.</p>
<a href="index.html">Home</a> &nbsp; / &nbsp; <a href="evidence.html">Guide evidence</a> &nbsp; / &nbsp; <a href="research.html#sources">Research sources</a> &nbsp; / &nbsp; <a href="#main">Back to top ↑</a>
</div></footer>
</body></html>
"""


def home(book):
    chapters = []
    for i, g in enumerate(groups, 1):
        ids = g["ids"]
        chapters.append(f"""<a href="research.html#ch-{i:02}"><span>{i:02} &nbsp; / &nbsp; Ideas {ids[0]:02}–{ids[-1]:02}</span>
<strong>{esc(g['title'])}</strong><small>{esc(g['where'])} <b>↗</b></small></a>""")
    notes = "".join(f'<a href="research.html#{c.anchor}"><span>{c.num}</span><strong>{esc(c.title)}</strong><b>↗</b></a>'
                    for c in book.onward)
    tpl = (TEMPLATES / "home.html").read_text(encoding="utf-8")
    out = tpl.replace("@CHAPTERGRID@", "\n".join(chapters)).replace("@NOTES@", notes)
    out = out.replace("@CHAPTERS@", str(len(book.chapters))).replace("@RECORDS@",str(len(book.refs)))
    out = out.replace("@PAGES@", str(len(PdfReader(PDF).pages)))
    return page("Sahara Lab | Where can the Sahara grow?",
                "Explore 72 field proposals, a research book, 12 calculators and an eight-year drought experiment for the Sahara and Sahel.",
                out, ["sequence", "home"], "home")


def inline(s, book):
    def citation(m):
        rid = m[1]
        if rid not in book.refs:
            return rid
        return f'<a class="cite" href="#ref-{rid}" title="{esc(book.refs[rid]["title"])}">[{rid}]</a>'
    return CITE.sub(citation, BOLD.sub(r"<strong>\1</strong>", esc(s)))


def table(block, book, heading):
    html = ['<div tabindex="0" role="region" aria-label="Table · '+esc(heading)+'" class="scrollable"><table><thead>']
    for i, row in enumerate(block.rows):
        if i == 1:
            html.append("</thead><tbody>")
        html.append("<tr>")
        for j, value in enumerate(row):
            t = inline(value, book)
            html.append(f'<th scope="col">{t}</th>' if i == 0 else
                        f'<th scope="row">{t}</th>' if j == 0 else f'<td>{t}</td>')
        html.append("</tr>")
    return "".join(html) + "</tbody></table></div>"


def chapter_html(ch, following, book):
    links = []
    for b in ch.blocks:
        if b.kind == "h2":
            n = b.number + "  " if b.number else ""
            links.append(f'<li><a href="#{b.anchor}">{esc(n+b.text)}</a></li>')
    extra = ""
    if ch.num == "13":
        extra = '<div class="actions"><a class="btn primary" href="index.html#drought">Run all 70 orders ↗</a><a class="under" href="assets/zmerten.csv" download>Download the Zmerten CSV</a></div>'
    if ch.num == "15":
        extra = '<div class="actions"><a class="btn primary" href="explorer.html?calc=budget#lab">Try the budget ↗</a><a class="under" href="data/annual-ledger.csv" download>Annual ledger ↓</a><a class="under" href="data/finance-scenarios.csv" download>432 scenarios ↓</a></div>'
    if ch.num=="35":
        extra = '<div class="actions"><a class="btn primary" href="explorer.html?calc=desalination#lab">Test one percent ↗</a><a class="under" href="data/tree-allocations.csv" download>Monthly allocations ↓</a></div>'
    if ch.num=="36":
        extra = '<div class="actions"><a class="btn primary" href="explorer.html?calc=town-scenarios#lab">Test the town ↗</a><a class="under" href="data/two-outages.csv" download>Daily ledger ↓</a><a class="under" href="data/outages.csv" download>Outage tests ↓</a></div>'
    if ch.num in ("49","50"):
        extra = '<div class="actions"><a class="btn primary" href="atlas.html">Compare stations ↗</a><a class="under" href="data/station-months.csv" download>All months ↓</a><a class="under" href="data/station-pairs.csv" download>Station pairs ↓</a></div>'
    if ch.num=="50":
        extra = '<div class="actions"><a class="btn primary" href="atlas.html#cistern">Try the roof experiment ↗</a><a class="under" href="data/roof-service.csv" download>2,295 cases ↓</a><a class="under" href="data/roof-months.csv" download>Monthly ledgers ↓</a></div>'
    if ch.num=="51":
        extra = '<div class="actions"><a class="btn primary" href="explorer.html?calc=budget#lab">Price a farm package ↗</a><a class="under" href="data/niger-items.csv" download>80 items ↓</a><a class="under" href="data/niger-renewal.csv" download>72 schedules ↓</a></div>'
    resources={
        "54":("replay.html","Replay rainfall"), "55":("replay.html","Explore dry gaps"),
        "56":("data/avdat-comparison.csv","Forty plot readings ↓"),
        "73":("water.html","Explore water supply"), "74":("water.html","Test the critical day"),
        "75":("data/gum.csv","180 gum scenarios ↓"), "76":("data/power.csv","810 electricity cases ↓"),
        "77":("field.html#packages","Compare packages"), "78":("field.html","Open the field notebook"),
        "79":("ideas/index.html","Compare the proposals"),
        "80":("explorer.html?calc=desalination#lab","Test one percent ↗"),
        "81":("data/desalination-cases.csv","15 plant cases ↓")}
    if ch.num in resources:
        url,label=resources[ch.num]
        extra = f'<div class="actions"><a class="btn primary" href="{url}">{label}</a></div>'
    content = [f"""<article id="{ch.anchor}" class="chapter">
<div class="eyebrow">Ch. {ch.num} &nbsp;/&nbsp; {esc(ch.region)}</div>
<h2>{esc(ch.title)}</h2>
<p class="lead">{inline(ch.blocks[0].text, book)}</p>
{extra}
{figures.markup(ch.num, lambda v: inline(v, book))}
<details class="sectionnav"><summary>In this chapter</summary><ul>{''.join(links)}</ul></details>"""]
    previous = ""
    heading = ch.title
    for b in ch.blocks[1:]:
        kind = b.kind
        if previous == "li" and kind != "li":
            content.append("</ul>")
        text = inline(b.text, book)
        if kind == "h2":
            tag = ""
            heading = b.text
            if b.number:
                d = ideas[int(b.number)-1]
                tag = f'<span>Proposal {b.number} &nbsp; / &nbsp; {d["stage"]} &nbsp; / &nbsp; Cost {d["cost"]}</span>'
            if ch.is_study and b.number:
                tag=f'<span>Study {b.number} &nbsp; / &nbsp; {esc(d["t"])}</span>'
            content.append(f'<h3 id="{b.anchor}"><a href="#{b.anchor}">{tag}{text}</a></h3>')
            if b.number in book.studies:
                row=book.studies[b.number]
                other=(f'<a href="#idea-{b.number}">Read the proposal</a>' if ch.is_study
                       else f'<a href="#study-{b.number}">Read the study design</a>')
                content.append(f'<div class="pair">{other}<a href="studies.html#cost-{b.number}">Edit the study budget ↗</a><a href="ideas/{b.number}.html">Proposal page ↗</a></div>')
        elif kind == "h3":
            content.append(f"<h4>{text}</h4>")
        elif kind == "table":
            content.append(table(b, book, heading))
        elif kind == "li":
            if previous != "li":
                content.append("<ul>")
            content.append(f"<li>{text}</li>")
        else:
            content.append(f"<p>{text}</p>")
        previous = kind
    if previous == "li":
        content.append("</ul>")
    if following:
        next_link = f'<a href="#{following.anchor}">Next &nbsp; / &nbsp; {esc(following.title)} →</a>'
    else:
        next_link = '<a href="#sources">Next &nbsp; / &nbsp; Sources →</a>'
    content.append(f'<div class="chfoot"><a href="#contents">Contents ↑</a>{next_link}</div></article>')
    return "\n".join(content)


def research(book):
    toc = [f'<a href="#{c.anchor}"><span>{c.num}</span>{esc(c.title)}</a>' for c in book.chapters]
    toc.append('<a href="#sources"><span>S</span>Sources and evidence notes</a>')
    header = f"""<main class="wrap reader" id="main">
<aside id="contents">
<a class="eyebrow" href="#main">Research book &nbsp;/&nbsp; 04</a>
<div id="find" hidden><label for="q">Find a topic or source</label>
<input id="q" type="search" autocomplete="off" placeholder="Try fog, Niger or 37">
<p id="hits" role="status"></p><div id="found"></div></div>
<nav id="toc" aria-label="Chapters">{''.join(toc)}</nav>
</aside>
<div id="reading">
<div class="readhead"><p class="eyebrow">Sahara Lab &nbsp;/&nbsp; Research book</p>
<h1>Where can the<br>Sahara grow?</h1>
<p class="lead">{len(book.chapters)} chapters on land, water and the choices people face in the Sahara and Sahel.</p>
<div class="actions"><a href="Sahara-Lab-Research.pdf" class="btn primary">Research PDF ↓</a>
<a class="under" href="explorer.html#p5">Cost and verdict key ↗</a></div>
<p class="note">Select a heading to link to it. Bracketed keys open the source record. Use Back to return to your place. The field guide has its own numbered bibliography.</p>
</div>"""
    chapters = [chapter_html(ch, book.chapters[i+1] if i+1 < len(book.chapters) else None, book)
                for i, ch in enumerate(book.chapters)]
    sources = [f"""<article id="sources"><p class="eyebrow">Evidence &nbsp; / &nbsp; Reading list</p>
<h2>Sources and evidence notes</h2>
<p>The {len(book.refs)} records link to {len(set(r['url'] for r in book.refs.values()))} different addresses. A study may recur under different keys, and two URLs can describe a single study. Counts describe the reading list. They do not measure replication.</p>
<a class="under" href="data/references.csv" download>Download research bibliography ↓</a>"""]
    for rid, r in book.refs.items():
        chapter_links = " &nbsp; ".join(f'<a href="#{ch.anchor}">Ch. {ch.num}</a>' for ch in book.used[rid])
        sources.append(f"""<section class="source" id="ref-{rid}"><h3><span>{rid}</span><a href="{esc(r['url'])}">{esc(r['title'])} ↗</a></h3>
<p>{esc(r['author'])} · {esc(r['year'])}</p>
<p>{esc(r['note'])}</p><small>{chapter_links}</small></section>""")
    sources.append('</article></div><a class="up" href="#contents">Contents ↑</a></main>')
    return page("Sahara Lab | Research book",
                "Field studies, experiments, critical assessments and sources for 72 proposals in the Sahara and Sahel.",
                "\n".join([header]+chapters+sources), ["read"], "book")


def build(book):
    figures.insert_studies(book)
    book.export()
    (DOCS / "index.html").write_text(home(book), encoding="utf-8")
    (DOCS / "research.html").write_text(research(book), encoding="utf-8")
    ledger=page("Sahara Lab | Study budgets",
                "Price and compare 72 early investigations of proposals for the Sahara and Sahel.",
                studies.render(book),["studies"],"studies")
    (DOCS / "studies.html").write_text(ledger, encoding="utf-8")
    atlas.export()
    station_page=page("Sahara Lab | Station atlas",
                "Compare monthly temperatures and precipitation at 51 stations in northern Africa, the Sahel and Israel.",
                atlas.render(),["roof","atlas"],"atlas")
    (DOCS/"atlas.html").write_text(station_page,encoding="utf-8")
    audit = page("Sahara Lab | Field guide evidence",
                 "Check the findings and limits behind all 85 numbered sources in the Sahara field guide.",
                 evidence.render(), ["evidence"], "evidence")
    (DOCS/"evidence.html").write_text(audit, encoding="utf-8")
    weather = page("Sahara Lab | Historical rainfall replay",
                   "Compare roof water storage against seventeen years of rainfall records from Niger.",
                   replay.render(), ["replay"], "replay")
    (DOCS/"replay.html").write_text(weather, encoding="utf-8")
    field.build(book,page)
    print(book.summary())


if __name__ == "__main__":
    build(Book("--draft" in sys.argv))
