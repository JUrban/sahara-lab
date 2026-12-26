"""Source for zero-baseline figures, common to print and web."""
from html import escape
import json

from manuscript import ROOT


FIGURES = json.loads((ROOT / "data" / "figures.json").read_text(encoding="utf-8"))


def geometry(spec):
    limit = max(row[1] for row in spec["series"])
    assert limit > 0
    for name,value in spec["series"]:
        assert value >= 0
        yield name, f"{value:,}", value / limit


def markup(num, inline):
    if num not in FIGURES:
        return ""
    f = FIGURES[num]
    bars = [
        f'<div><span>{escape(name)}</span><i aria-hidden="true"><b style="width:{100*size:.4f}%"></b></i>'
        f'<strong>{value}</strong></div>' for name,value,size in geometry(f)
    ]
    return (f'<figure class="evidence" id="fig-{num}">'
            f'<div class="eyebrow">{escape(f["type"])} &nbsp; / &nbsp; {num}</div>'
            f'<p class="charttitle">{escape(f["title"])}</p>'
            f'<div class="unit">{escape(f["unit"])}</div>'
            '<div class="stripes">'+ "".join(bars) + '</div>'
            f'<figcaption>{inline(f["note"])}</figcaption></figure>')

def insert_studies(book):
    """Plot recalculated totals directly from the six study bills."""
    for ch in book.chapters:
        if not ch.is_study:
            continue
        rows=[["Study " + s.num, s.total] for s in book.studies.values() if s.chapter==ch.num]
        if rows:
            FIGURES[ch.num]=dict(type="Illustrative budgets",title="What would the first investigation cost?",
                                 unit="US dollars for the proposed work",
                                 series=rows,
                                 note="These studies answer different questions. Prices are assumptions. Each amount covers only the study described below.")
