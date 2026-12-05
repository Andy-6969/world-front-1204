"""Flat, bold drawings for each story, as inline SVG.

Every drawing is laid out on a 200 x 60 canvas; the page shows it with
preserveAspectRatio slice, so wide lead panels crop a little top and bottom
and the subject is kept in the middle band (y 8..52).
"""

NAVY = "#14213d"
RED = "#c8102e"
GOLD = "#f2a900"
SKY = "#bfd9ec"
SAND = "#f3e3c3"
GREEN = "#2e7d4f"
GREY = "#6b7280"
WHITE = "#ffffff"


def _svg(body, bg):
    return (f'<svg viewBox="0 0 200 60" preserveAspectRatio="xMidYMid slice" '
            f'xmlns="http://www.w3.org/2000/svg"><rect width="200" height="60" fill="{bg}"/>{body}</svg>')


def mourning():
    # Kyiv skyline at dusk, a flag at half-mast and a row of candles
    body = '<rect x="0" y="34" width="200" height="26" fill="#1b2a4a"/>'
    for x, h in ((96, 18), (112, 26), (130, 14), (146, 30), (166, 20), (182, 24)):
        body += f'<rect x="{x}" y="{40 - h}" width="13" height="{h + 2}" fill="#2c3e66"/>'
    body += '<rect x="22" y="6" width="2.4" height="48" fill="#d9d9d9"/>'
    body += '<rect x="24.4" y="20" width="24" height="7" fill="#0057b7"/><rect x="24.4" y="27" width="24" height="7" fill="#ffd700"/>'
    for i in range(9):
        x = 60 + i * 13
        body += f'<rect x="{x}" y="44" width="5" height="12" fill="#f5f0e6"/>'
        body += f'<ellipse cx="{x + 2.5}" cy="40.5" rx="2.2" ry="3.6" fill="{GOLD}"/>'
    return _svg(body, "#0f1a33")


def rout():
    # three falling market lines, each panel with its market and the day's figure
    body = ""
    for i, (place, fig) in enumerate((("SEOUL", "KOSPI −5.01%"), ("TOKYO", "CHIPS DOWN"), ("NEW YORK", "NVIDIA −7.8%"))):
        x0 = 19 + i * 42
        body += f'<rect x="{x0}" y="6" width="40" height="50" rx="3" fill="#1d2b4f"/>'
        body += f'<text x="{x0 + 4}" y="14" font-size="5.6" font-family="Segoe UI" font-weight="700" fill="#cfd8ea">{place}</text>'
        body += f'<text x="{x0 + 3}" y="22" font-size="5.9" font-family="Segoe UI" font-weight="800" fill="#ff8a80">{fig}</text>'
        body += (f'<polyline points="{x0 + 4},28 {x0 + 11},27 {x0 + 17},31 {x0 + 23},30 {x0 + 30},37 {x0 + 32},43 {x0 + 37},50" '
                 f'fill="none" stroke="#ff6b6b" stroke-width="2.4" stroke-linejoin="round"/>')
    return _svg(body, "#0f1a33")


def payrolls():
    # monthly job bars, the last one dipping below zero
    body = '<line x1="20" y1="36" x2="186" y2="36" stroke="#14213d" stroke-width="1.2"/>'
    for i, h in enumerate((20, 14, 17, 9, 11, 6, 8, 4)):
        body += f'<rect x="{24 + i * 18}" y="{36 - h}" width="12" height="{h}" fill="{GREEN}"/>'
    body += f'<rect x="168" y="36" width="12" height="8" fill="{RED}"/>'
    body += f'<text x="162" y="47" font-size="7.5" text-anchor="end" font-family="Segoe UI" font-weight="800" fill="{RED}">NOV −6,000</text>'
    body += f'<text x="24" y="47" font-size="6.5" font-family="Segoe UI" font-weight="700" fill="#14213d">forecast +86,000</text>'
    return _svg(body, "#e8f1ea")


def bank():
    # central bank front with a rising arrow
    body = f'<polygon points="40,18 80,6 120,18" fill="{NAVY}"/><rect x="42" y="18" width="76" height="4" fill="{NAVY}"/>'
    for x in range(46, 118, 14):
        body += f'<rect x="{x}" y="23" width="7" height="24" fill="#3d4f7a"/>'
    body += f'<rect x="38" y="47" width="84" height="5" fill="{NAVY}"/>'
    body += f'<polyline points="132,46 150,34 160,40 182,14" fill="none" stroke="{RED}" stroke-width="4"/>'
    body += f'<polygon points="176,10 188,9 186,21" fill="{RED}"/>'
    return _svg(body, "#f6ead2")


def tanker():
    # a tanker on dark water with a naval mine below
    body = '<rect x="0" y="36" width="200" height="24" fill="#1e3a5f"/>'
    body += '<polygon points="40,28 160,28 150,40 50,40" fill="#3a3a3a"/><rect x="128" y="18" width="18" height="10" fill="#e5e5e5"/>'
    body += f'<rect x="62" y="22" width="40" height="6" fill="{RED}"/>'
    body += '<path d="M70 22 q4 -12 10 -6 q4 -10 10 0" fill="#ff8c1a"/>'
    body += '<circle cx="100" cy="52" r="5" fill="#111"/>'
    for a in range(0, 360, 45):
        body += f'<rect x="99" y="44.5" width="2" height="15" fill="#111" transform="rotate({a} 100 52)"/>'
    return _svg(body, "#8fb3d1")


def papua():
    # green highlands with houses and smoke
    body = '<polygon points="0,44 40,14 80,40 120,10 170,38 200,24 200,60 0,60" fill="#2f6b3a"/>'
    for x in (30, 92, 150):
        body += f'<rect x="{x}" y="40" width="18" height="12" fill="#7a4b2a"/><polygon points="{x - 3},40 {x + 9},31 {x + 21},40" fill="#a33"/>'
    body += '<path d="M100 30 q-6 -10 2 -16 q-4 -8 4 -12" fill="none" stroke="#777" stroke-width="3"/>'
    return _svg(body, "#cfe3d4")


def boat():
    # a small boat tipping in a dark sea, a lifebuoy
    body = '<rect x="0" y="34" width="200" height="26" fill="#21466b"/>'
    body += '<polygon points="70,30 130,40 124,48 74,40" fill="#8a8f98" transform="rotate(-14 100 40)"/>'
    body += '<circle cx="150" cy="44" r="6" fill="none" stroke="#ff7a1a" stroke-width="3.4"/>'
    body += '<path d="M0 36 q10 -4 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="#9cc1e0" stroke-width="1.4"/>'
    return _svg(body, "#5b7fa6")


def train():
    # an armoured green train running home
    body = '<rect x="0" y="46" width="200" height="3" fill="#555"/>'
    for i in range(3):
        x = 22 + i * 54
        body += f'<rect x="{x}" y="24" width="50" height="20" rx="3" fill="#1f5a3a"/><rect x="{x + 4}" y="28" width="42" height="5" fill="#f2c14e"/>'
        body += f'<circle cx="{x + 10}" cy="46" r="3" fill="#222"/><circle cx="{x + 40}" cy="46" r="3" fill="#222"/>'
    body += f'<circle cx="182" cy="14" r="7" fill="{GOLD}"/>'
    return _svg(body, "#f4d9a8")


def cell():
    # prison bars and a folder marked SECRET
    body = '<rect x="60" y="22" width="80" height="34" rx="2" fill="#c9a66b"/><rect x="60" y="18" width="30" height="8" rx="2" fill="#c9a66b"/>'
    body += f'<text x="100" y="45" font-size="11" text-anchor="middle" font-family="Segoe UI" font-weight="800" fill="{RED}">SECRET</text>'
    for x in (8, 22, 36, 150, 164, 178, 192):
        body += f'<rect x="{x}" y="0" width="4" height="60" fill="#2b2b2b"/>'
    body += '<rect x="0" y="6" width="54" height="3" fill="#2b2b2b"/><rect x="146" y="6" width="54" height="3" fill="#2b2b2b"/>'
    return _svg(body, "#d9d4c7")


def strike():
    # a red train behind a no-entry sign
    body = '<rect x="0" y="46" width="200" height="3" fill="#555"/>'
    body += f'<rect x="20" y="24" width="120" height="20" rx="8" fill="{RED}"/>'
    for x in range(30, 130, 16):
        body += f'<rect x="{x}" y="28" width="10" height="6" fill="#fff"/>'
    body += f'<circle cx="166" cy="30" r="15" fill="{RED}"/><rect x="155" y="27" width="22" height="6" fill="#fff"/>'
    return _svg(body, "#e9eef3")


def heat():
    # a blazing sun and a thermometer in the red
    body = f'<circle cx="70" cy="30" r="14" fill="{GOLD}"/>'
    for a in range(0, 360, 30):
        body += f'<rect x="68.5" y="6" width="3" height="8" fill="{GOLD}" transform="rotate({a} 70 30)"/>'
    body += '<rect x="126" y="8" width="10" height="38" rx="5" fill="#fff" stroke="#333" stroke-width="1.2"/>'
    body += f'<rect x="128.5" y="16" width="5" height="32" fill="{RED}"/><circle cx="131" cy="50" r="8" fill="{RED}"/>'
    return _svg(body, "#ffd9a0")


def gavel():
    # a court bench with a gavel striking
    body = f'<rect x="30" y="38" width="140" height="18" fill="#6b4226"/><rect x="30" y="34" width="140" height="5" fill="#8a5a36"/>'
    body += '<rect x="96" y="12" width="30" height="12" rx="2" fill="#4a2c17" transform="rotate(-20 111 18)"/>'
    body += '<rect x="108" y="20" width="4" height="22" fill="#4a2c17" transform="rotate(-20 111 18)"/>'
    return _svg(body, "#dfe6f0")


def blast():
    # a plant with a starburst over it
    body = '<rect x="40" y="30" width="110" height="26" fill="#55606e"/><rect x="58" y="12" width="9" height="20" fill="#55606e"/>'
    body += '<polygon points="118,4 124,18 138,12 130,24 146,30 128,32 134,46 120,36 110,48 110,32 96,30 110,24 104,10" fill="#ff8c1a"/>'
    body += f'<circle cx="120" cy="28" r="6" fill="{GOLD}"/>'
    return _svg(body, "#d6dbe2")


def summit():
    # flags of Mercosur members over a round table
    body = '<ellipse cx="100" cy="48" rx="70" ry="8" fill="#6b4a2a"/>'
    flags = (("#74acdf", "#fff", "#74acdf"), ("#009c3b", "#ffdf00", "#009c3b"),
             ("#fff", "#0038a8", "#fff"), ("#d52b1e", "#fff", "#0038a8"))
    for i, (a, b, c) in enumerate(flags):
        x = 42 + i * 32
        body += f'<rect x="{x + 11}" y="12" width="1.6" height="34" fill="#444"/>'
        body += f'<rect x="{x - 6}" y="12" width="17" height="4" fill="{a}"/><rect x="{x - 6}" y="16" width="17" height="4" fill="{b}"/><rect x="{x - 6}" y="20" width="17" height="4" fill="{c}"/>'
    return _svg(body, "#e3eef8")


def stand():
    # a witness lectern with microphones
    body = '<polygon points="76,26 124,26 118,58 82,58" fill="#5a3e2b"/><rect x="72" y="22" width="56" height="6" fill="#7a5638"/>'
    body += '<rect x="96" y="8" width="2" height="16" fill="#222"/><rect x="104" y="10" width="2" height="14" fill="#222"/>'
    body += '<circle cx="97" cy="8" r="3" fill="#222"/><circle cx="105" cy="10" r="3" fill="#222"/>'
    return _svg(body, "#f0e2c8")


def crowd():
    # a line of protesters with a yellow flag
    body = ""
    for i in range(12):
        x = 18 + i * 14
        body += f'<circle cx="{x}" cy="34" r="5" fill="#2b2b2b"/><rect x="{x - 6}" y="40" width="12" height="20" rx="4" fill="#3b3b3b"/>'
    body += '<rect x="120" y="6" width="1.6" height="30" fill="#444"/><rect x="121.6" y="6" width="22" height="13" fill="#ffd400"/>'
    return _svg(body, "#e7dccb")


def chess():
    # chessboard strip with a king and a queen
    body = ""
    for i in range(20):
        for j in range(3):
            if (i + j) % 2 == 0:
                body += f'<rect x="{i * 10}" y="{30 + j * 10}" width="10" height="10" fill="#8b5a2b"/>'
    body += '<rect x="80" y="14" width="12" height="18" rx="2" fill="#111"/><circle cx="86" cy="10" r="5" fill="#111"/>'
    body += '<rect x="108" y="16" width="12" height="16" rx="2" fill="#fff" stroke="#111"/><circle cx="114" cy="12" r="4.5" fill="#fff" stroke="#111"/>'
    return _svg(body, "#f1e4cc")


def menorah():
    # a menorah with the first candle lit
    body = '<rect x="66" y="50" width="68" height="5" fill="#b8860b"/><rect x="98" y="30" width="4" height="22" fill="#b8860b"/>'
    for i in range(9):
        x = 64 + i * 9
        h = 26 if i == 4 else 22
        body += f'<rect x="{x}" y="{52 - h - 8}" width="4" height="{h - 14}" fill="#e8e8f8"/>'
    body += f'<ellipse cx="102" cy="{52 - 26 - 11}" rx="2.6" ry="4" fill="{GOLD}"/>'
    body += f'<ellipse cx="138" cy="{52 - 22 - 11}" rx="2.6" ry="4" fill="{GOLD}"/>'
    body += '<rect x="64" y="40" width="76" height="3" fill="#b8860b"/>'
    return _svg(body, "#1d2550")


DRAW = {name: fn for name, fn in globals().items()
        if callable(fn) and not name.startswith("_")}
