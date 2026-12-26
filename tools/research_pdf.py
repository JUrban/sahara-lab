"""Typeset the research book. Links, page offsets and outlines use explicit destinations."""
from __future__ import annotations

import io
import json
from math import ceil
import sys
from html import escape
from pathlib import Path
from statistics import median

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (
    BaseDocTemplate, Flowable, Frame, HRFlowable, KeepTogether,
    PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle,
)

import figures

from manuscript import ROOT, ASSETS, BOLD, CITE, PDF, YEAR, Book, ideas

W, H = A4
L = 59
WIDTH = W-2*L
INK = "#133831"
SEA = "#124b40"
RUST = "#a13e21"
GOLD = "#ffca7a"
MUTED = "#49635d"
CREAM = "#fcfaf2"
PALE = "#edf2e8"
LINE = "#cedbd4"
SAND = "#f6ead7"
WHITE = "#ffffff"
hexcolor = colors.HexColor
for name, filename in [
    ("Body", "dm-sans/DMSans_400Regular"), ("Bold", "dm-sans/DMSans_700Bold"),
    ("Serif", "fraunces/Fraunces_400Regular"), ("Mono", "dm-mono/DMMono_400Regular"),
]:
    pdfmetrics.registerFont(TTFont(name, str(ASSETS / "fonts" / (filename+".ttf"))))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="Bold", italic="Body", boldItalic="Bold")


def style(name, face, size, leading, color=INK, **options):
    return ParagraphStyle(name, fontName=face, fontSize=size, leading=leading,
                          textColor=hexcolor(color), allowWidows=0, allowOrphans=0,
                          spaceAfter=options.pop("spaceAfter", 0), **options)


body = style("body", "Body", 11.15, 15.55, spaceAfter=8.2)
lead = style("intro", "Body", 13.1, 18.4, SEA, spaceAfter=12)
bullet = style("bullet", "Body", 11.15, 15.55, leftIndent=16, spaceAfter=5, bulletFontName="Body")
ch_title = style("chapter", "Serif", 30, 34, spaceAfter=11, keepWithNext=True)
heading = style("heading", "Serif", 19, 22.7, SEA, spaceBefore=10, spaceAfter=7, keepWithNext=True)
subhead = style("sub", "Bold", 12.5, 15.5, RUST, spaceBefore=5, spaceAfter=4, keepWithNext=True)
label = style("label", "Mono", 9.5, 13, RUST, spaceAfter=8, keepWithNext=True)
tag = style("tag", "Mono", 9, 12, RUST, spaceBefore=14, spaceAfter=4, keepWithNext=True)
cell_head = style("headercell", "Bold", 9.45, 12.1, WHITE)
cell_body = style("cell", "Body", 9.55, 12.3)
ref_title = style("citation", "Bold", 10.6, 13.6, SEA, spaceAfter=2.5)
ref_main = style("reference", "Body", 9.55, 12.7, spaceAfter=2)
ref_note = style("locator", "Body", 9.5, 12.4, MUTED, spaceAfter=3)
ref_url = style("refurl", "Mono", 8.15, 10.1, RUST, spaceAfter=3, splitLongWords=True)
toc_style = style("toc", "Serif", 14.2, 16.8, SEA)


_translations = json.loads((ROOT/'data/print-translations.json').read_text(encoding='utf-8'))
def print_text(source):
    if not source.isascii():
        for key in sorted(_translations, key=len, reverse=True):
            source=source.replace(key,_translations[key])
    return source.translate(str.maketrans("ʿ₀₁₂₃₄₅₆₇₈₉","’0123456789"))


def rich(source, records):
    source = print_text(source)
    def cite(m):
        label = m[1]
        text = f'<font name="Mono" color="{RUST}" size="8.6">[{label}]</font>'
        return f'<link href="#ref-{label}">{text}</link>' if label in records else text
    return CITE.sub(cite, BOLD.sub(r"<b>\1</b>", escape(source, quote=False)))


def link(url, label):
    return f'<link href="{escape(url, quote=True)}">{escape(print_text(label), quote=False)}</link>'


def anchor(obj, key, label=None, depth=0, running=None):
    obj._sl_entry = (key, label, depth, running)
    return obj


def txt(c, x, y, string, face="Body", size=11, color=INK, right=False):
    c.setFont(face, size)
    c.setFillColor(hexcolor(color))
    (c.drawRightString if right else c.drawString)(x, y, print_text(string))


class FigureCard(Flowable):
    """The public data file provides all displayed labels and magnitudes."""
    def __init__(self, number, records):
        super().__init__()
        self.number = number
        self.spec = figures.FIGURES[number]
        self.width = WIDTH
        self.bars = list(figures.geometry(self.spec))
        self.foot = Paragraph(rich(self.spec["note"], records), ref_note)
        self.foot.wrap(WIDTH-34, 120)
        self.height = 89 + 18*len(self.bars) + self.foot.height
        self.spaceAfter=9
        self.spaceBefore=3

    def draw(self):
        c = self.canv
        h = self.height
        c.setFillColor(hexcolor(PALE))
        c.rect(0,0,WIDTH,h,fill=1,stroke=0)
        c.setFillColor(hexcolor(SEA))
        c.rect(0,0,3.2,h,fill=1,stroke=0)
        txt(c,17,h-17,self.spec["type"].upper()+"   /   "+self.number,"Mono",8.6,RUST)
        assert pdfmetrics.stringWidth(self.spec["title"],"Serif",15.6) <= WIDTH-34
        txt(c,17,h-37,self.spec["title"],"Serif",15.6,INK)
        txt(c,17,h-52,self.spec["unit"],"Body",10,MUTED)
        for i,(name,value,portion) in enumerate(self.bars):
            y = h-72-i*18
            assert pdfmetrics.stringWidth(name,"Body",9.9) < 126,(name,self.number)
            txt(c,17,y,name,"Body",9.9,INK)
            c.setFillColor(hexcolor("#d3dfd3"))
            c.rect(151,y+.2,WIDTH-229,7,fill=1,stroke=0)
            c.setFillColor(hexcolor(SEA))
            c.rect(151,y+.2,(WIDTH-229)*portion,7,fill=1,stroke=0)
            txt(c,WIDTH-17,y,value,"Mono",9.9,SEA,True)
        self.foot.drawOn(c,17,11)



class Cover(Flowable):
    def __init__(self, book):
        super().__init__()
        self.book = book
        self.width = WIDTH
        self.height = 630

    def draw(self):
        c = self.canv
        # Absolute page geometry, independent of the frame padding.
        c.saveState()
        c.resetTransforms()
        c.setFillColor(hexcolor(INK))
        c.rect(0, 0, W, H, fill=1, stroke=0)
        txt(c, L, H-67, "SAHARA LAB    /    RESEARCH BOOK", "Mono", 11.4, GOLD)
        txt(c, W-L, H-67, "04", "Mono", 11.4, GOLD, True)
        txt(c, L-2, H-147, "Where can the", "Serif", 51, CREAM)
        txt(c, L-2, H-203, "Sahara grow?", "Serif", 51, CREAM)
        txt(c, L, H-249, "Seventy-two proposals for the Sahara and Sahel,", "Body", 16.4, CREAM)
        txt(c, L, H-272, "from living roots to engineered rain.", "Body", 16.4, CREAM)
        c.drawImage(str(ASSETS / "sahara.jpg"), 0, 105, W, W*2/3)
        txt(c, L, 65, "Research and writing by ChatGPT", "Bold", 11.2, CREAM)
        txt(c, L, 44, YEAR + "   /   Field studies, models and research notes", "Body", 10.2, CREAM)
        txt(c, W-L, 54, "CONTENTS  >", "Mono", 10.3, GOLD, True)
        c.linkAbsolute("", "contents", (W-L-89, 39, W-L+5, 75), thickness=0)
        c.restoreState()


class TocRow(Flowable):
    def __init__(self, key, number, title, page):
        super().__init__()
        self.key = key
        self.number = number
        self.page = page
        self.title = Paragraph(escape(title), toc_style)
        self.width = WIDTH
        self.height = max(31, self.title.wrap(WIDTH-88, 130)[1]+12)
        self.height = max(32, self.height)

    def draw(self):
        c = self.canv
        txt(c, 0, self.height/2-3, self.number, "Mono", 10, RUST)
        self.title.drawOn(c, 37, (self.height-self.title.height)/2+1)
        txt(c, WIDTH, self.height/2-3, str(self.page), "Mono", 10.4, SEA, True)
        c.setLineWidth(.48)
        c.setStrokeColor(hexcolor(LINE))
        c.line(0, 0, WIDTH, 0)
        c.linkRect("", self.key, (0, 0, WIDTH, self.height), relative=1, thickness=0)


class ResearchDoc(BaseDocTemplate):
    def __init__(self, fp):
        super().__init__(fp, pagesize=A4, title="Sahara Lab | Where can the Sahara grow?",
                         author="ChatGPT", subject="A research book on restoration, water and land",
                         pageCompression=1, invariant=1, lang="en")
        self.addPageTemplates(PageTemplate(id="normal", frames=[
            Frame(L, 57, WIDTH, H-115, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        ], onPageEnd=self.decorate))
        self.pages = {}
        self.running = ""

    def afterFlowable(self, flowable):
        if not hasattr(flowable, "_sl_entry"):
            return
        key, title, depth, running = flowable._sl_entry
        if key in self.pages:
            raise ValueError(f"Duplicate destination {key}")
        self.pages[key] = self.page
        c = self.canv
        c.bookmarkHorizontalAbsolute(key, min(H, self.frame._y + flowable.height + 28))
        if title:
            c.addOutlineEntry(title, key, level=depth, closed=True)
        if running:
            self.running = running

    def decorate(self, c, doc):
        if self.page == 1:
            return
        c.saveState()
        c.setLineWidth(.5)
        c.setStrokeColor(hexcolor(LINE))
        c.line(L, H-43, W-L, H-43)
        c.line(L, 43, W-L, 43)
        txt(c, L, H-32, "SAHARA LAB   /   RESEARCH BOOK", "Mono", 8.6, SEA)
        txt(c, W-L, H-32, self.running.upper(), "Mono", 8.6, MUTED, True)
        txt(c, L, 25, "CONTENTS", "Mono", 8.3, RUST)
        txt(c, L+67, 25, "SOURCES", "Mono", 8.3, RUST)
        txt(c, W-L, 25, f"{self.page:03d}", "Mono", 9.3, SEA, True)
        c.linkAbsolute("", "contents", (L-3, 17, L+55, 40), thickness=0)
        c.linkAbsolute("", "sources", (L+64, 17, L+118, 40), thickness=0)
        c.restoreState()


def table_for(rows, records):
    n = len(rows[0])
    weights = [(max(10, median(len(r[col]) for r in rows) + max(len(r[col]) for r in rows)*.25))**.45
               for col in range(n)]
    widths = [WIDTH*(.45/n+.55*t/sum(weights)) for t in weights]
    cells = [[Paragraph(rich(v, records), cell_head if i == 0 else cell_body) for v in row]
             for i, row in enumerate(rows)]
    t = Table(cells, widths, repeatRows=1, hAlign="LEFT", spaceBefore=4, spaceAfter=11)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), hexcolor(SEA)),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [hexcolor(PALE), hexcolor(CREAM)]),
        ("LINEBELOW", (0, -1), (-1, -1), .6, hexcolor(LINE)),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5.3),
        ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("NOSPLIT", (0, 0), (-1, 2)), ("NOSPLIT", (0, -2), (-1, -1)),
    ]))
    return t


def story(book, pages):
    yield anchor(Cover(book), "cover", "Sahara Lab")
    yield PageBreak()
    yield anchor(Paragraph("READING MAP   /   EDITION 04", label), "contents", "Contents", running="Contents")
    yield Paragraph("Contents", ch_title)
    yield Paragraph("Choose a chapter below. Proposal numbers 01–72 match the field guide. "
                    "Bracketed letters and numbers link directly to the research records. "
                    "The foot of every page leads back here.", body)
    yield Spacer(1, 4)
    entries = len(book.chapters) + 1
    step = ceil(entries / ceil(entries / 15))
    for i, ch in enumerate(book.chapters):
        if i and i % step == 0:
            yield PageBreak()
            yield Paragraph("READING MAP   /   CONTINUED", label)
            yield Paragraph("Contents", ch_title)
        yield TocRow(ch.anchor, ch.num, ch.title, pages.get(ch.anchor, "···"))
    if len(book.chapters) % step == 0:
        yield PageBreak()
        yield Paragraph("Contents", ch_title)
    yield TocRow("sources", "S", "Sources and evidence notes", pages.get("sources", "···"))
    yield Spacer(1, 16)
    yield Paragraph("The cover is a concept illustration of water collecting behind earthen banks. "
                    "All research and writing are AI-assisted. Verify local rights, measurements, engineering "
                    "and costs with the people affected before using a proposal.", ref_note)

    for ch in book.chapters:
        yield PageBreak()
        num = ch.num
        # Vary paragraph spacing a little to keep the last section together.
        chapter_body = body.clone("chapter-" + num)
        if num in {"03", "24", "63"}:
            chapter_body.leading = 15.18
            chapter_body.spaceAfter = 7.3
        elif num == "04":
            chapter_body.leading = 14.72
            chapter_body.spaceAfter = 6.55
        elif num == "20":
            chapter_body.leading = 15.05
            chapter_body.spaceAfter = 7.1
        banner = f"CHAPTER {num}   /   {ch.region.upper()}"
        yield anchor(Paragraph(escape(banner), label), ch.anchor, f"{num}   {ch.title}", running=f"{num}   /   {ch.region}")
        yield Paragraph(escape(ch.title), ch_title)
        for block in ch.blocks:
            kind = block.kind
            t = rich(block.text, book.refs)
            if kind == "table":
                yield table_for(block.rows, book.refs)
            elif kind == "h2":
                if block.number:
                    info = ideas[int(block.number)-1]
                    intro = f"PROPOSAL {block.number}   /   {info['stage'].upper()}   /   COST {info['cost']}"
                    if ch.is_study:
                        intro = f"STUDY {block.number}   /   " + link("#idea-" + block.number, "RETURN TO PROPOSAL " + block.number)
                    elif block.number in book.studies:
                        intro += "   /   " + link("#study-" + block.number, "STUDY BUDGET >")
                    yield anchor(Paragraph(intro, tag), block.anchor, block.number + "  " + block.text, depth=1)
                    yield Paragraph(t, heading)
                else:
                    yield anchor(Paragraph(t, heading), block.anchor)
            elif kind == "li":
                yield Paragraph(t, bullet, bulletText="•")
            else:
                yield Paragraph(t, {"p": chapter_body, "h3": subhead, "lead": lead}[kind])

            if kind == "lead" and num in figures.FIGURES:
                yield FigureCard(num, book.refs)

    yield PageBreak()
    yield anchor(Paragraph("EVIDENCE   /   READING LIST", label), "sources", "Sources and evidence notes", running="Sources")
    yield Paragraph("Sources and evidence notes", ch_title)
    yield Paragraph(f"The {len(book.refs):,} entries below use {len(set(r['url'] for r in book.refs.values())):,} different URLs. "
                    "A study can appear in more than one chapter or under more than one key. "
                    "These counts measure the size of the reading list, not independent replications. "
                    "Arabic titles are translated here. See the web edition for original titles. Choose a title or address to open the source. Chapter numbers lead back to the text.", body)
    for rid, r in book.refs.items():
        name = f"<font name=\"Mono\" color=\"{RUST}\">{rid}</font>   " + link(r["url"], r["title"])
        back = "  ".join(link("#" + ch.anchor, ch.num) for ch in book.used[rid])
        parts = [
            anchor(Paragraph(name, ref_title), "ref-"+rid),
            Paragraph(escape(print_text(r["author"] + "  ·  " + r["year"])) + f'   /   <font color="{RUST}">Ch. {back}</font>', ref_main),
            Paragraph(escape(print_text(r["note"])), ref_note),
            Paragraph(link(r["url"], r["url"]), ref_url),
            HRFlowable(width="100%", thickness=.45, color=hexcolor(LINE), spaceBefore=3, spaceAfter=8),
        ]
        yield KeepTogether(parts)


def build(book, target=PDF):
    figures.insert_studies(book)
    pages = {}
    for trial in range(3):
        data = io.BytesIO()
        d = ResearchDoc(data)
        d.build(list(story(book, pages)))
        if pages == d.pages:
            Path(target).write_bytes(data.getvalue())
            print(f"Research book: {d.page} pages. {len(pages)} destinations.")
            return pages
        pages = d.pages
    raise RuntimeError("Page map did not converge")


if __name__ == "__main__":
    build(Book("--draft" in sys.argv))
