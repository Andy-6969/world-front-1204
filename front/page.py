"""Compose the 4 December 2026 page as one HTML file (out/page.html)."""
import os
from html import escape
from pathlib import Path

import art
import atlas
import edition as ed

ROOT = Path(__file__).resolve().parents[1]


def lead(s):
    return (f'<div class="lead"><div class="art">{art.DRAW[s["art"]]()}<div class="num">{s["n"]}</div>'
            f'<div class="tag">{escape(s["tag"])}</div></div>'
            f'<div class="body"><div class="kick2">{escape(s["kicker"])}</div>'
            f'<h2 class="serif">{escape(s["head"])}</h2><p>{escape(s["dek"])}</p>'
            f'<p class="why"><b>WHY IT MATTERS</b> {escape(s["why"])}</p></div>'
            f'<div class="foot"><span>Fri 4 Dec · {escape(s["src"])}</span><span class="pill {s["pill"]}">{s["pill"]}</span></div></div>')


def card(s):
    return (f'<div class="card"><div class="art">{art.DRAW[s["art"]]()}<span class="badge">{escape(s["badge"])}</span></div><div class="num">{s["n"]}</div>'
            f'<div class="body"><div class="kick2">{escape(s["kicker"])}</div>'
            f'<h3 class="serif">{escape(s["head"])}</h3><p>{escape(s["dek"])}</p></div>'
            f'<div class="foot"><span>{escape(s["src"])}</span><span class="pill {s["pill"]}">{s["pill"]}</span></div></div>')


def briefs():
    return ed.ALSO + ed.ALSO_MORE


def also():
    first = len(ed.LEADS) + len(ed.CARDS) + 1
    rows = [f'<div class="row"><i>{first + i}</i><b>{escape(place)}</b> {escape(text)}</div>'
            for i, (place, text, _src) in enumerate(briefs())]
    ncol = 3
    per = (len(rows) + ncol - 1) // ncol
    cols = "".join(f'<div>{"".join(rows[c * per:(c + 1) * per])}</div>' for c in range(ncol))
    return (f'<div class="also cols{ncol}"><h4>ALSO ON FRIDAY 4 DECEMBER <span>stories {first}–{first + len(rows) - 1}</span></h4>'
            f'<div class="cols">{cols}</div></div>')


def region_counts():
    """Stories per continent, counted from the edition itself, for the masthead."""
    counts = {}
    for region in ed.REGIONS.values():
        counts[region] = counts.get(region, 0) + 1
    cells = [f"{r} {counts[r]}" for r in ed.REGION_ORDER if r in counts]
    half = (len(cells) + 1) // 2
    sep = " · "
    return f'<span>{sep.join(cells[:half])}</span><span>{sep.join(cells[half:])}</span>'


def breadth():
    """The fields the page covers, listed under the map."""
    sep = " · "
    return (f'<div class="index"><div class="h">{len(ed.FIELDS)} FIELDS COVERED</div>'
            f'<div>{escape(sep.join(ed.FIELDS))}</div></div>')


def mapbox(stories, pins):
    note = breadth() if os.environ.get("BREADTH") else '<div class="note">Red pins: the three lead stories.</div>'
    return (f'<div class="map"><h4>WHERE · PINS 1–{len(stories)}</h4>'
            f'{atlas.world(pins)}{note}</div>')


def footer():
    return (f'<div class="check"><b>DATE CHECK</b> — {escape(ed.DATE_CHECK)}<br>{escape(ed.DATED)}</div>'
            '<div class="legend"><span class="pill CONFIRMED">CONFIRMED</span> 2+ outlets '
            '<span class="pill OFFICIAL">OFFICIAL</span> the authority’s own word '
            '<span class="pill REPORTED">REPORTED</span> one outlet’s figures '
            '<span class="pill CLAIM">CLAIM</span> one side, unverified '
            '<span class="sep">Times UTC · drawings are illustrations</span></div>')


def page():
    stories = ed.LEADS + ed.CARDS
    total = len(stories) + len(briefs())
    pins = [(s["n"], s["at"], s["n"] <= len(ed.LEADS)) for s in stories]
    date = ed.DATE.replace("2026", '<span class="yr">2026</span>')
    nums = "".join(f'<div class="n"><b class="serif">{escape(v)}<sup>{r}</sup></b><span>{escape(t)}</span></div>' for v, t, r in ed.NUMBERS)
    tl = "".join(f'<span><span class="t">{t}</span> {escape(x)}</span>' for t, x in ed.TIMELINE)
    css = (ROOT / "front" / "style.css").read_text(encoding="utf-8")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="mast"><div class="kick">THE WORLD IN ONE DAY</div><h1 class="serif">{date}</h1>
<div class="deck">{escape(ed.DECK)}</div>
<div class="count"><b class="serif">{total} STORIES</b>{region_counts() if os.environ.get("BREADTH") else "<span>6 CONTINENTS · ALL DATED 4 DEC</span>"}</div></div>
<div class="nums"><div class="lab">FRIDAY IN NUMBERS</div>{nums}</div>
<div class="tl"><span class="h">FRIDAY, UTC</span>{tl}</div>
<div class="leads">{"".join(lead(s) for s in ed.LEADS)}</div>
<div class="grid">{"".join(card(s) for s in ed.CARDS)}</div>
<div class="bottom">{mapbox(stories, pins)}{also()}</div>
{footer()}
</body></html>"""


if __name__ == "__main__":
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    (out / "page.html").write_text(page(), encoding="utf-8")
    print("wrote", out / "page.html")
