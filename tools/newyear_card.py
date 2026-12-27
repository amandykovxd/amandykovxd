#!/usr/bin/env python3
"""New Year card for the profile README.

An animated pixel-art cat (frames in assets/cat-sheet.png, described by
assets/cat-sheet.json) in a snowy night scene with a garland, a countdown to
the new year, this year's contribution count and the public projects worked on
this year. Writes assets/newyear.svg. Standard library only.

    GITHUB_TOKEN=... python3 tools/newyear_card.py

Projects are the user's and qoima-wallet's public, non-fork repositories
with commits this year. If the API cannot be reached,
the numbers from the last successful run (tools/newyear_data.json) are used.
CARD_DATE=YYYY-MM-DD overrides today's date, for testing the countdown.
"""

import base64
import datetime as dt
import json
import os
import random
import urllib.request
from pathlib import Path

USER = "amandykovxd"
ORGS = ["qoima-wallet"]
SKIP = {"amandykovxd", ".github"}
FLAGSHIP = "qoima"
NEW_YEAR = 2027
ASTANA = dt.timezone(dt.timedelta(hours=5))

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "newyear.svg"
CACHE = ROOT / "tools" / "newyear_data.json"

SHEET = ROOT / "assets" / "cat-sheet.png"
SHEET_META = ROOT / "assets" / "cat-sheet.json"

CARD_W, CARD_H = 880, 440
GROUND = 398              # y of the snow line under the cat
CAT_CX = 190              # x of the cat's centre
TEXT_X = 392

# ---------------------------------------------------------------- data

def api(path, query=None):
    token = os.environ.get("GITHUB_TOKEN", "")
    if query is None:
        req = urllib.request.Request("https://api.github.com/" + path)
    else:
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": query}).encode(), method="POST")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "profile-newyear-card")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch(year):
    q = ('query{user(login:"%s"){contributionsCollection(from:"%d-01-01T00:00:00Z",'
         'to:"%d-12-31T23:59:59Z"){contributionCalendar{totalContributions} '
         'commitContributionsByRepository(maxRepositories:50){contributions{totalCount} '
         'repository{name isPrivate isFork owner{login}}}}}}' % (USER, year, year))
    c = api(None, q)["data"]["user"]["contributionsCollection"]
    owners = {USER, *ORGS}
    projects = [{"name": r["repository"]["name"], "commits": r["contributions"]["totalCount"]}
                for r in c["commitContributionsByRepository"]
                if not r["repository"]["isPrivate"] and not r["repository"]["isFork"]
                and r["repository"]["owner"]["login"] in owners and r["repository"]["name"] not in SKIP]
    projects.sort(key=lambda p: (p["name"] != FLAGSHIP, -p["commits"], p["name"]))
    return {"year": year, "contributions": c["contributionCalendar"]["totalContributions"],
            "projects": projects}


def load_data(year):
    try:
        data = fetch(year)
        CACHE.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
        return data
    except Exception as exc:  # network or token trouble: keep yesterday's numbers
        print(f"fetch failed ({exc}); using {CACHE.name}")
        return json.loads(CACHE.read_text())


# ---------------------------------------------------------------- pixel font

FONT_ROWS = {
    "A": ".###. #...# #...# ##### #...# #...# #...#",
    "B": "####. #...# #...# ####. #...# #...# ####.",
    "C": ".###. #...# #.... #.... #.... #...# .###.",
    "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####",
    "F": "##### #.... #.... ####. #.... #.... #....",
    "G": ".###. #...# #.... #.### #...# #...# .####",
    "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
    "J": "..### ...#. ...#. ...#. ...#. #..#. .##..",
    "K": "#...# #..#. #.#.. ##... #.#.. #..#. #...#",
    "L": "#.... #.... #.... #.... #.... #.... #####",
    "M": "#...# ##.## #.#.# #.#.# #...# #...# #...#",
    "N": "#...# #...# ##..# #.#.# #..## #...# #...#",
    "O": ".###. #...# #...# #...# #...# #...# .###.",
    "P": "####. #...# #...# ####. #.... #.... #....",
    "Q": ".###. #...# #...# #...# #.#.# #..#. .##.#",
    "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "S": ".#### #.... #.... .###. ....# ....# ####.",
    "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "U": "#...# #...# #...# #...# #...# #...# .###.",
    "V": "#...# #...# #...# #...# #...# .#.#. ..#..",
    "W": "#...# #...# #...# #.#.# #.#.# #.#.# .#.#.",
    "X": "#...# #...# .#.#. ..#.. .#.#. #...# #...#",
    "Y": "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#..",
    "Z": "##### ....# ...#. ..#.. .#... #.... #####",
    "0": ".###. #...# #..## #.#.# ##..# #...# .###.",
    "1": "..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.",
    "2": ".###. #...# ....# ...#. ..#.. .#... #####",
    "3": "####. ....# ....# .###. ....# ....# ####.",
    "4": "...#. ..##. .#.#. #..#. ##### ...#. ...#.",
    "5": "##### #.... ####. ....# ....# #...# .###.",
    "6": ".###. #.... #.... ####. #...# #...# .###.",
    "7": "##### ....# ...#. ..#.. .#... .#... .#...",
    "8": ".###. #...# #...# .###. #...# #...# .###.",
    "9": ".###. #...# #...# .#### ....# ....# .###.",
    ":": "..... ..#.. ..#.. ..... ..#.. ..#.. .....",
    "%": "##..# ##..# ...#. ..#.. .#... #..## #..##",
    ".": "..... ..... ..... ..... ..... .##.. .##..",
    ",": "..... ..... ..... ..... .##.. ..#.. .#...",
    "-": "..... ..... ..... ##### ..... ..... .....",
    "!": "..#.. ..#.. ..#.. ..#.. ..#.. ..... ..#..",
    "+": "..... ..#.. ..#.. ##### ..#.. ..#.. .....",
    "#": ".#.#. .#.#. ##### .#.#. ##### .#.#. .#.#.",
    "_": "..... ..... ..... ..... ..... ..... #####",
    " ": "..... ..... ..... ..... ..... ..... .....",
}
FONT = {ch: rows.split() for ch, rows in FONT_ROWS.items()}


def text_width(s, scale):
    return len(s) * 6 * scale - scale


def text_path(s, x, y, scale):
    d = []
    for i, ch in enumerate(s.upper()):
        gx = x + i * 6 * scale
        for r, row in enumerate(FONT.get(ch, FONT[" "])):
            c = 0
            while c < 5:
                if row[c] == "#":
                    run = 1
                    while c + run < 5 and row[c + run] == "#":
                        run += 1
                    d.append(f"M{gx + c * scale} {y + r * scale}h{run * scale}v{scale}h-{run * scale}z")
                    c += run
                else:
                    c += 1
    return "".join(d)


def text(s, x, y, scale, fill):
    return f'<path fill="{fill}" d="{text_path(s, x, y, scale)}"/>'


# ---------------------------------------------------------------- scene

def garland():
    out = ['<path d="M14 16 Q227 64 440 16 Q653 64 866 16" fill="none" stroke="#3a4560" stroke-width="2"/>']
    colors = ["#ff5a6a", "#ffd166", "#5ee08f", "#6cc6ff"]
    i = 0
    for x0, x1 in ((14, 440), (440, 866)):
        for k in range(1, 10):
            t = k / 10
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * (x0 + x1) / 2 + t * t * x1
            y = (1 - t) ** 2 * 16 + 2 * (1 - t) * t * 64 + t * t * 16
            c = colors[i % 4]
            cls = "l1" if i % 2 == 0 else "l2"
            out.append(f'<g class="{cls}"><circle cx="{x:.1f}" cy="{y + 12:.1f}" r="11" fill="{c}" opacity=".18"/>'
                       f'<rect x="{x - 3:.1f}" y="{y - 1:.1f}" width="6" height="5" fill="#5b6680"/>'
                       f'<ellipse cx="{x:.1f}" cy="{y + 11:.1f}" rx="5" ry="7" fill="{c}"/>'
                       f'<rect x="{x - 2.5:.1f}" y="{y + 6:.1f}" width="2" height="3" fill="#ffffff" opacity=".7"/></g>')
            i += 1
    return "".join(out)


def tree(x, y, size):
    """A pixel fir with a star; (x, y) is the bottom centre of the trunk."""
    p = 4
    out = [f'<rect x="{x - p}" y="{y - 2 * p}" width="{2 * p}" height="{2 * p}" fill="#5a3b2e"/>']
    top = y - 2 * p - size * p
    for row in range(size):
        half = 1 + row // 2 + (row % 4 == 3)
        yy = top + row * p
        out.append(f'<rect x="{x - half * p}" y="{yy}" width="{2 * half * p}" height="{p}" '
                   f'fill="{"#1f7a4d" if row % 3 else "#2a9960"}"/>')
    for row, dx, c in ((4, -1, "#ff5a6a"), (7, 2, "#ffd166"), (10, -2, "#6cc6ff"), (12, 3, "#ff5a6a")):
        if row < size:
            out.append(f'<rect class="tw" style="animation-delay:-{row * 0.3:.1f}s" x="{x + dx * p}" '
                       f'y="{top + row * p}" width="{p}" height="{p}" fill="{c}"/>')
    out.append(f'<path fill="#ffd166" d="M{x - p // 2} {top - 3 * p}h{p}v{p}h{p}v{p}h-{p}v{p}h-{p}v-{p}h-{p}v-{p}h{p}z"/>')
    return "".join(out)


# ---------------------------------------------------------------- card

def moon(cx, cy, r, p=3):
    """A pixel crescent: a disc with a second, offset disc taken away."""
    d = []
    for gy in range(-r, r + 1):
        for gx in range(-r, r + 1):
            if gx * gx + gy * gy <= r * r and (gx - r * 0.55) ** 2 + (gy + r * 0.3) ** 2 > (r * 0.9) ** 2:
                d.append(f"M{cx + gx * p} {cy + gy * p}h{p}v{p}h-{p}z")
    return (f'<circle cx="{cx}" cy="{cy}" r="{r * p * 1.45:.0f}" fill="#fff3c4" opacity=".07"/>'
            f'<path fill="#fff3c4" d="{"".join(d)}"/>')


def forest(rnd):
    """Two rows of distant firs along the horizon, for depth."""
    out = []
    for color, base, count, hmin, hmax in (("#141e3d", 386, 26, 26, 54), ("#18244a", 394, 20, 16, 34)):
        d = []
        x = -10
        while x < CARD_W + 10:
            h = rnd.randrange(hmin, hmax)
            w = h * 0.55
            steps = h // 4
            for i in range(steps):
                half = round(w * (i + 1) / steps / 2 / 2) * 2
                d.append(f"M{x - half} {base - h + i * 4}h{2 * half}v4h-{2 * half}z")
            x += rnd.randrange(22, 40)
        out.append(f'<path fill="{color}" d="{"".join(d)}"/>')
    return "".join(out)


def chips(projects, x0, y0, width):
    """Project names as small pixel chips; a thin bar inside shows relative commits."""
    out, x, y = [], x0, y0
    most = max(p["commits"] for p in projects) or 1
    for p in projects:
        name = p["name"].upper()
        w = text_width(name, 2) + 20
        if x + w > x0 + width:
            x, y = x0, y + 38
        main = p["name"] == FLAGSHIP
        edge, ink, bar = ("#ffd166", "#ffd166", "#ffd166") if main else ("#2f3d6b", "#dfe6f7", "#6cc6ff")
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="4" fill="#141d3a" stroke="{edge}" stroke-width="2"/>')
        out.append(text(name, x + 10, y + 6, 2, ink))
        out.append(f'<rect x="{x + 10}" y="{y + 24}" width="{max(4, round((w - 20) * p["commits"] / most))}" height="2" fill="{bar}" opacity=".7"/>')
        x += w + 10
    return "".join(out)


def garland_y(x):
    """Height of the garland wire at x (the same curve garland() draws)."""
    x0, x1 = (14, 440) if x <= 440 else (440, 866)
    lo, hi = 0.0, 1.0
    for _ in range(40):
        t = (lo + hi) / 2
        bx = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * (x0 + x1) / 2 + t * t * x1
        lo, hi = (t, hi) if bx < x else (lo, t)
    return (1 - t) ** 2 * 16 + 2 * (1 - t) * t * 64 + t * t * 16


def cat():
    meta = json.loads(SHEET_META.read_text())
    fw, fh, n, fps = meta["frame_w"], meta["frame_h"], meta["frames"], meta["fps"]
    scale = meta.get("scale", 2)
    w, h = fw * scale, fh * scale
    x, y = CAT_CX - w // 2, GROUND - h + meta.get("sink", 0) * scale
    data = base64.b64encode(SHEET.read_bytes()).decode()
    style = (f".cat{{animation:cat {n / fps:.3f}s steps({n}) infinite}}"
             f"@keyframes cat{{from{{transform:translateX(0)}}to{{transform:translateX(-{w * n}px)}}}}")
    svg = ""
    if "pivot" in meta:  # an ornament hangs from the garland: tie the top of its thread to the wire
        px, py = meta["pivot"]  # the thread's fixed top pixel, the same in every frame
        tx, ty = x + px * scale, y + py * scale
        wire = round(garland_y(tx + scale / 2))
        top, bottom = min(wire, ty), max(wire, ty) + scale
        svg += (f'<rect x="{tx}" y="{top}" width="{scale}" height="{bottom - top}" '
                f'fill="{meta.get("thread_color", "#8c8799")}"/>')
    svg += (f'<ellipse cx="{CAT_CX}" cy="{GROUND + 3}" rx="{w * 0.42:.0f}" ry="8" fill="#0b1226" opacity=".35"/>'
           f'<clipPath id="catclip"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
           f'<g clip-path="url(#catclip)"><image class="cat" x="{x}" y="{y}" width="{w * n}" height="{h}" '
           f'preserveAspectRatio="none" image-rendering="optimizeSpeed" style="image-rendering:pixelated" '
           f'href="data:image/png;base64,{data}"/></g>')
    return svg, style, meta.get("label", "an animated pixel-art cat")


def build(data, today):
    total = data["contributions"]
    days = (dt.date(NEW_YEAR, 1, 1) - today).days
    if days > 1:
        countdown = f"{days} DAYS TO {NEW_YEAR}"
    elif days == 1:
        countdown = f"1 DAY TO {NEW_YEAR}"
    else:
        countdown = f"HELLO, {NEW_YEAR}!"

    rnd = random.Random(NEW_YEAR)
    cat_svg, cat_style, cat_label = cat()
    parts = [f'<defs><clipPath id="card"><rect width="{CARD_W}" height="{CARD_H}" rx="16"/></clipPath>'
             '<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#070b18"/><stop offset=".65" stop-color="#121a38"/>'
             '<stop offset="1" stop-color="#1d2a55"/></linearGradient>'
             '<radialGradient id="haze" cx=".22" cy=".78" r=".5"><stop offset="0" stop-color="#3a4f9a" stop-opacity=".35"/>'
             '<stop offset="1" stop-color="#3a4f9a" stop-opacity="0"/></radialGradient></defs>',
             '<g clip-path="url(#card)">',
             f'<rect width="{CARD_W}" height="{CARD_H}" fill="url(#sky)"/>',
             f'<rect width="{CARD_W}" height="{CARD_H}" fill="url(#haze)"/>']
    for _ in range(46):
        x, y, size = rnd.randrange(8, CARD_W - 8), rnd.randrange(60, 320), rnd.choice((2, 2, 2, 3))
        parts.append(f'<rect class="tw" style="animation-delay:-{rnd.random() * 4:.2f}s;animation-duration:{rnd.uniform(2.2, 4.5):.1f}s" '
                     f'x="{x}" y="{y}" width="{size}" height="{size}" fill="#cfdaff" opacity=".75"/>')
    parts.append(moon(812, 104, 9))
    parts.append('<path class="shoot" d="M600 74 l70 -26" stroke="#e8fbff" stroke-width="3" stroke-linecap="square"/>')
    parts.append(forest(rnd))
    parts.append('<path d="M0 404 Q120 390 240 399 T480 397 T720 401 T880 393 V440 H0 Z" fill="#dfe9fb"/>'
                 '<path d="M0 404 Q120 390 240 399 T480 397 T720 401 T880 393" fill="none" stroke="#ffffff" stroke-width="3"/>'
                 '<path d="M0 424 Q160 414 330 422 T660 418 T880 420 V440 H0 Z" fill="#c4d3ef"/>')
    for _ in range(18):
        x, y = rnd.randrange(10, CARD_W - 10), rnd.randrange(408, 432)
        parts.append(f'<rect class="tw" style="animation-delay:-{rnd.random() * 3:.2f}s" x="{x}" y="{y}" width="2" height="2" fill="#ffffff"/>')
    parts.append(tree(858, 398, 8))
    parts.append(tree(26, 404, 7))
    parts.append(garland())
    parts.append(cat_svg)

    x0 = TEXT_X
    parts.append(text("HAPPY NEW YEAR", x0, 96, 4, "#ffd166"))
    parts.append(text(countdown, x0, 140, 3, "#8ee8ff"))
    num = f"{total:,}"
    parts.append(text(num, x0, 196, 5, "#ffffff"))
    lx = x0 + text_width(num, 5) + 16
    parts.append(text("CONTRIBUTIONS", lx, 198, 2, "#9aa7c7"))
    parts.append(text(f"IN {data['year']}", lx, 218, 2, "#9aa7c7"))
    parts.append(chips(data["projects"][:8], x0, 262, CARD_W - x0 - 24))

    parts.append('<g class="snow">')
    for _ in range(64):
        size = rnd.choice((2, 3, 3, 4, 4, 5))
        x = rnd.randrange(0, CARD_W)
        parts.append(f'<rect class="{rnd.choice(("f1", "f2"))}" style="animation-duration:{rnd.uniform(8, 17):.1f}s;'
                     f'animation-delay:-{rnd.uniform(0, 17):.1f}s" x="{x}" y="-12" width="{size}" height="{size}" '
                     f'fill="#ffffff" opacity="{rnd.uniform(0.45, 0.95):.2f}"/>')
    parts.append('</g></g>')
    parts.append(f'<rect x="1" y="1" width="{CARD_W - 2}" height="{CARD_H - 2}" rx="15" fill="none" stroke="#2a3560" stroke-width="2"/>')

    names = ", ".join(p["name"] for p in data["projects"][:8])
    label = (f"New Year card: {cat_label} in a snowy night under a garland. Happy New Year, {countdown.lower()}. "
             f"{total:,} contributions in {data['year']}. Projects this year: {names}.")
    style = "<style>" + cat_style + """
.l1,.l2{animation:bl 1.6s steps(1,end) infinite}.l2{animation-delay:-.8s}
@keyframes bl{0%{opacity:1}50%{opacity:.35}}
.tw{animation:tw 2.6s steps(1,end) infinite}
@keyframes tw{0%{opacity:1}60%{opacity:.2}}
.shoot{opacity:0;animation:shoot 9s linear infinite}
@keyframes shoot{0%{opacity:0;transform:translate(0,0)}2%{opacity:1}9%{opacity:0;transform:translate(-280px,104px)}100%{opacity:0;transform:translate(-280px,104px)}}
.f1{animation:f1 10s linear infinite}.f2{animation:f2 10s linear infinite}
@keyframes f1{0%{transform:translate(0,0)}50%{transform:translate(14px,230px)}100%{transform:translate(0,470px)}}
@keyframes f2{0%{transform:translate(0,0)}50%{transform:translate(-14px,230px)}100%{transform:translate(0,470px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.snow{display:none}}
</style>"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{CARD_W}" height="{CARD_H}" '
            f'viewBox="0 0 {CARD_W} {CARD_H}" role="img" aria-label="{label}" shape-rendering="crispEdges">'
            f'<title>{label}</title>{style}{"".join(parts)}</svg>\n')


def main():
    override = os.environ.get("CARD_DATE")
    today = dt.date.fromisoformat(override) if override else dt.datetime.now(ASTANA).date()
    data = load_data(NEW_YEAR - 1)
    OUT.write_text(build(data, today))
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KiB)")


if __name__ == "__main__":
    main()
