"""Read the intentionally small Markdown subset used in the book.

The browser and PDF builds consume the same validated representation.
No Markdown is evaluated as HTML. New syntax needs an explicit renderer.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
RESEARCH = ROOT / "research"
TEMPLATES = ROOT / "templates"
sys.path.insert(0, str(ROOT / "guide"))
from make import groups, ideas, costs  # noqa: E402

CITE = re.compile(r'\[([A-Z]\d{2,3})\]')
BOLD = re.compile(r'\*\*(.+?)\*\*')
YEAR = "December 2026"
VERSION = "4.0"
RELEASE_DATE = "2026-12-26"
PDF = DOCS / "Sahara-Lab-Research.pdf"
MARKS = (
    "Southern fringe", "Fields & uplands", "Seasonal rivers", "Inland refuges",
    "Existing oases", "Towns & industry", "Air & fog", "Coastal farms",
    "Water networks", "Field inventions", "Megaprojects", "Climate",
    "Drought", "Monitoring", "Project finance", "Governance",
    "Negev", "Water reuse", "Morocco", "Egypt", "Niger", "Pastoralism",
    "Green Sahara", "Dust", "Foggaras", "Fossil water", "Namibia", "Solar power",
    "Invasive plants", "China", "Heat", "Rain", "Wetlands", "Wildlife",
    "Tree water use", "Supply interruptions",
)


@dataclass
class Block:
    kind: str
    text: str = ""
    anchor: str = ""
    number: str = ""
    rows: list | None = None

    def plain(self):
        if self.rows:
            return " ".join(cell for row in self.rows for cell in row)
        return self.text


@dataclass
class Chapter:
    num: str
    source: Path
    title: str
    blocks: list[Block]

    @property
    def anchor(self):
        return "ch-" + self.num

    @property
    def region(self):
        n = int(self.num)
        if n == 0:
            return "Orientation"
        if n <= len(MARKS):
            return MARKS[n-1]
        return self.source.stem[3:].replace("-", " ").capitalize()

    @property
    def proposals(self):
        return [b for b in self.blocks if b.number]

    @cached_property
    def cite(self):
        return list(dict.fromkeys(CITE.findall(self.plain())))

    def plain(self):
        return "\n".join([self.title] + [b.plain() for b in self.blocks])


def parse(path: Path, draft=False):
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    num = path.name[:2]
    assert re.fullmatch(r"\d\d-[\w-]+\.md", path.name), path
    assert lines[0].startswith("# "), path
    title = lines[0][2:].strip()
    blocks = []
    position = 1
    section = 0

    def is_table(line):
        return line.startswith("|") and line.endswith("|")

    while position < len(lines):
        line = lines[position].strip()
        position += 1
        if not line:
            continue
        if is_table(line):
            rows = [[c.strip() for c in line[1:-1].split("|")]]
            while position < len(lines) and is_table(lines[position].strip()):
                rows.append([c.strip() for c in lines[position].strip()[1:-1].split("|")])
                position += 1
            assert len(rows) >= 3 and all(len(r) == len(rows[0]) for r in rows), (path, rows)
            assert all(re.fullmatch(r":?-{2,}:?", c) for c in rows[1]), (path, rows[1])
            rows.pop(1)
            blocks.append(Block("table", rows=rows))
        elif line.startswith("## "):
            section += 1
            text = line[3:].strip()
            m = re.match(r"^(\d\d) (.+)", text) if 1 <= int(num) <= 12 else None
            if m:
                pid, description = m.groups()
                blocks.append(Block("h2", description, f"idea-{pid}", pid))
            else:
                blocks.append(Block("h2", text, f"sec-{num}-{section:02d}"))
        elif line.startswith("### "):
            blocks.append(Block("h3", line[4:]))
        elif line.startswith("- "):
            blocks.append(Block("li", line[2:]))
        elif line.startswith(("#", "|")):
            raise ValueError(f"{path}:{position} unsupported syntax {line}")
        else:
            while position < len(lines) and lines[position].strip() and not lines[position].startswith(("#", "|", "- ")):
                line += " " + lines[position].strip()
                position += 1
            blocks.append(Block("p" if blocks else "lead", line))
    assert blocks and blocks[0].kind == "lead", path
    chapter = Chapter(num, path, title, blocks)
    assert "[" not in CITE.sub("", chapter.plain()), (path, "Malformed citation")
    assert "*" not in BOLD.sub("", chapter.plain()), (path, "Unpaired bold")
    if not draft and 1 <= int(num) <= 12:
        expected = groups[int(num)-1]["ids"]
        assert [int(b.number) for b in chapter.proposals] == expected, (path, expected)
    return chapter


class Book:
    def __init__(self, draft=False):
        self.chapters = [parse(p, draft) for p in sorted(RESEARCH.glob("[0-9][0-9]-*.md"))]
        self.refs = {}
        for file in sorted((ROOT / "data").glob("[A-Z].json")):
            for r in json.loads(file.read_text(encoding="utf-8")):
                assert all(isinstance(r[k], str) and r[k].strip() for k in ("id", "url", "year", "author", "title", "note")), r
                assert re.fullmatch(file.stem + r"\d{2,3}", r["id"]) and r["id"] not in self.refs, r
                assert urlparse(r["url"]).scheme == "https" and urlparse(r["url"]).netloc, r
                self.refs[r["id"]] = r
        self.by_num = {c.num: c for c in self.chapters}
        assert len(self.by_num) == len(self.chapters)
        self.words = sum(len(CITE.sub("", c.plain()).split()) for c in self.chapters)
        self.used = {r: [c for c in self.chapters if r in c.cite] for r in self.refs}
        missing = {i for c in self.chapters for i in c.cite if i not in self.refs}
        unused = [r for r, cs in self.used.items() if not cs]
        if not draft:
            assert set(f"{i:02}" for i in range(14)) <= set(self.by_num), self.by_num.keys()
            assert not missing, sorted(missing)
            assert not unused, unused
            assert sum(len(c.proposals) for c in self.chapters) == 72
        self.onward = [c for c in self.chapters if int(c.num) > 12]

    def summary(self):
        return (f"{len(self.chapters)} chapters, {self.words:,} words excluding citation keys, "
                f"{len(self.refs)} records, {len({r['url'] for r in self.refs.values()})} distinct URLs")

    def export(self):
        out = DOCS / "data"
        out.mkdir(exist_ok=True)
        for name, rows in (
            ("references", [{**r, "chapters": " ".join(c.num for c in self.used[rid])}
                            for rid, r in self.refs.items()]),
            ("proposals", [{"proposal": i["n"], "title": i["t"], "status": i["stage"],
                           "cost_band": i["cost"], "illustrative_scope_usd": costs[ord(i["cost"])-65],
                           "proposal_text": i["d"], "test_or_stop": i["c"],
                           "chapter": (i["n"]-1)//6+1, "research_anchor": f"idea-{i['n']:02}"}
                           for i in ideas]),
        ):
            with (out / (name+".csv")).open("w", newline="", encoding="utf-8-sig") as f:
                writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)


if __name__ == "__main__":
    print(Book("--draft" in sys.argv).summary())
