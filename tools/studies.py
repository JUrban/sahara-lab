"""Static study ledger. The budget editor progressively enhances plain tables."""
from html import escape
from manuscript import TEMPLATES, groups


def row(n,k,line):
    label=escape(line['item'])
    amount=line['quantity']
    price=line['rate_usd']
    total=line['subtotal_usd']
    return f"""<tr data-item="{k}"><th scope="row">{label}</th>
<td data-qty="{amount}">{amount:,}</td><td data-price="{price}">{price:,}</td><td class="amount">{total:,}</td></tr>"""


def panel(study):
    n=study.num
    card=study.card
    group=(int(n)-1)//6+1
    costs="".join(row(n,k,l) for k,l in enumerate(study.lines,1))
    return f"""<details class="estimate" id="cost-{n}" data-group="{group}" data-stage="{card['stage']}" data-total="{study.total}">
<summary><span class="proposal-id">{n}</span><span class="study-title"><small>{card['stage']} &nbsp; / &nbsp; {escape(card['t'])}</small>
<strong>{escape(study.title)}</strong></span><span class="subtotal">${study.total:,}</span><span aria-hidden="true" class="more"></span></summary>
<div class="studybody">
<p>{escape(card['d'])}</p>
<div class="pair"><a href="research.html#{study.anchor}">Read the investigation and its assumptions ↗</a>
<a href="research.html#idea-{n}">Check the proposal ↗</a><a href="explorer.html#i{int(n)}">Field guide ↗</a></div>
<div class="scrollable" role="region" aria-label="Study {n} costs" tabindex="0"><table>
<caption>Investigation {n} &nbsp; / &nbsp; Illustrative US dollars</caption>
<thead><tr><th scope="col">Item and unit</th><th scope="col">Quantity</th>
<th scope="col">USD per unit</th><th scope="col">Subtotal</th></tr></thead>
<tbody>{costs}</tbody><tfoot><tr><th colspan="3" scope="row">Illustrative study total</th>
<td class="sum">${study.total:,}</td></tr></tfoot></table></div>
<div class="editor" hidden><p class="feedback" role="status"></p>
<div class="actions"><button type="button" class="btn primary export">Export study CSV ↓</button>
<button type="button" class="linkbutton reset">Reset study {n}</button>
<a class="under" href="#cost-{n}">Link to study {n}</a></div></div>
</div></details>"""


def render(book):
    options="".join(f'<option value="{i}">{i:02} · {escape(group["title"])}</option>' for i,group in enumerate(groups,1))
    items="\n".join(panel(case) for case in book.studies.values())
    template=(TEMPLATES/"studies.html").read_text(encoding="utf-8")
    return template.replace("@STUDIES@",items).replace("@FILTERS@",options)

