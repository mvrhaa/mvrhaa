from __future__ import annotations

import base64
import collections
import functools
import hashlib
import html
import io
import json
import math
import os
import pathlib
import re
import urllib.error
import urllib.request

from fontTools import subset
from fontTools.ttLib import TTFont

NAME = "Ruslan Murha"
HANDLE = "mvrhaa"
ABOUT = ("Security, DevOps and cloud", "CS student at PJATK, Warsaw")
LINKS = (
    ("linkedin", "https://www.linkedin.com/in/ruslan-murha-08309638a"),
    ("telegram @mvrhaa", "https://t.me/mvrhaa"),
)
NOTE = "Click a project to open its repository."
SKIP = {HANDLE.lower()}
DESCRIPTIONS = {
    "lod-qa/lodqa": "Team of 5, 1st place in the Quantum Optimization track at IBM Qiskit Fall Fest 2026. "
                    "Picks the level of detail for every 3D object under a triangle budget as a QUBO, solved with QAOA in Qiskit.",
}
ROWS = 10
SITE = f"https://{HANDLE}.github.io/"
HIDE = {"d": "(max-width: 1011px)", "m": "(min-width: 1012px)"}
PHONE_WIDTH = 440

ROOT = pathlib.Path(__file__).resolve().parent
OUT_DIR = ROOT / "assets"
DATA = ROOT / "data" / "repos.json"
README = ROOT / "README.md"
BIO = ROOT / "bio.md"
FONTS = ROOT / "fonts"

BG, PANEL, EDGE, INK, BODY, DIM = "#131211", "#1c1a18", "#2b2926", "#e8e2d6", "#a8a195", "#8f887c"
LINE, RING, SEAL = "#3d3a35", "#2b2926", "#e5533d"
AREAS = (("security", "#7c9fe6"), ("apps", "#e2ad45"), ("research", "#5cc6a0"))
AREA_OF = {
    "log-watcher": "security", "web-crawler": "security",
    "lod-qa/lodqa": "research", "curvelq": "research", "phantasm": "research",
    "minibank": "apps", "brokenlinkchecker": "apps", "lainai": "apps",
}
DEFAULT_AREA = "apps"
AWARDS = {"lod-qa/lodqa"}
KANJI = (
    ("守", "Defend", "web security, networks"),
    ("築", "Build", "Docker, GitHub Actions"),
    ("雲", "Cloud", "AWS IAM, VPC"),
)
JP_STACK = ("'Noto Serif JP','Hiragino Mincho ProN','Yu Mincho','YuMincho','Noto Serif CJK JP',"
            "'Source Han Serif JP',serif")
LANG_COLORS = {
    "Python": "#6cb6ff", "Java": "#f0883e", "TypeScript": "#b083f0", "JavaScript": "#e3b341",
    "Swift": "#f47067", "Go": "#39c5cf", "Rust": "#dea584", "C++": "#f778ba", "C": "#8ddb8c",
    "C#": "#57ab5a", "Kotlin": "#d2a8ff", "Shell": "#a5d6ff", "HTML": "#ff938a",
}
SPARE = ("#56d364", "#ffa198", "#79c0ff", "#e2c541", "#bc8cff", "#ff9bce")
OTHER = "#8b949e"
FACES = {"regular": ("Figtree-Regular.ttf", 400), "semibold": ("Figtree-SemiBold.ttf", 600)}
FAMILY = "rm-figtree"
STACK = f"{FAMILY},'Avenir Next','Segoe UI',Helvetica,Arial,sans-serif"
BLANK = '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1" viewBox="0 0 1000 1"/>'


def api(path: str, raw: bool = False):
    headers = {
        "Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json",
        "User-Agent": "profile-readme-generator",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        body = response.read().decode("utf-8")
    return body if raw else json.loads(body)


def plain(text: str) -> str:
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[`*]", "", text).strip()


def first_sentence(markdown: str) -> str:
    lines = [line.strip() for line in markdown.splitlines()]
    para: list[str] = []
    i = 0
    while i < len(lines):
        s = lines[i]
        i += 1
        if s and set(s) <= set("=-"):
            para = []
            continue
        if not s or s.startswith(("#", "!", "<", ">", "|", "```", "[!", "- ", "* ")):
            if para:
                break
            continue
        para.append(s)
    text = plain(" ".join(para))
    if text.endswith(":"):
        items: list[str] = []
        for s in lines[i:]:
            if s.startswith(("- ", "* ")):
                items.append(plain(s[2:]))
            elif s or items:
                break
        if items:
            return f"{text} {', '.join(items)}"
    m = re.match(r"(.+?[.!?])(\s|$)", text)
    return (m.group(1) if m else text).strip()


def readme_line(full_name: str) -> str:
    try:
        return first_sentence(api(f"/repos/{full_name}/readme", raw=True))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return ""
        raise


def entry(r: dict) -> dict:
    full = r["full_name"]
    about = DESCRIPTIONS.get(full) or (r["description"] or "").strip() or readme_line(full)
    own = r["owner"]["login"].lower() == HANDLE.lower()
    return dict(name=r["name"] if own else full, url=r["html_url"], lang=r["language"] or "Other",
                date=r["created_at"][:10], about=about)


def pinned() -> list[str]:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is needed to read the pinned repositories")
    query = ('{ user(login: "%s") { pinnedItems(first: 6, types: REPOSITORY) '
             '{ nodes { ... on Repository { nameWithOwner isPrivate } } } } }' % HANDLE)
    request = urllib.request.Request(
        "https://api.github.com/graphql", data=json.dumps({"query": query}).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-readme-generator",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))
    if data.get("errors"):
        raise SystemExit(f"GitHub GraphQL error: {data['errors']}")
    return [n["nameWithOwner"] for n in data["data"]["user"]["pinnedItems"]["nodes"] if not n["isPrivate"]]


def fetch_repos() -> list[dict]:
    items = [r for r in api(f"/users/{HANDLE}/repos?type=owner&per_page=100")
             if not (r["fork"] or r["archived"] or r["private"] or r["name"].lower() in SKIP)]
    for full in pinned():
        r = api(f"/repos/{full}")
        if not r["private"] and r["name"].lower() not in SKIP and all(i["full_name"] != r["full_name"] for i in items):
            items.append(r)
    return sorted((entry(r) for r in items), key=lambda r: (r["date"], r["name"]), reverse=True)


@functools.lru_cache(maxsize=None)
def metrics(face: str):
    font = TTFont(FONTS / FACES[face][0])
    return font.getBestCmap(), font["hmtx"].metrics, font["head"].unitsPerEm


def width(s: str, face: str, size: float) -> float:
    cmap, hmtx, upm = metrics(face)
    fallback = hmtx[cmap[ord("n")]][0]
    return sum(hmtx[cmap[ord(c)]][0] if ord(c) in cmap else fallback for c in s) * size / upm


def wrap(text: str, face: str, size: float, room: float, max_lines: int) -> list[str]:
    lines: list[str] = []
    current = ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if not current or width(trial, face, size) <= room:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines[:max_lines]


def font_face(face: str, chars: set[str]) -> str:
    font = TTFont(FONTS / FACES[face][0], recalcTimestamp=False)
    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = ["kern", "tnum"]
    subsetter = subset.Subsetter(options)
    subsetter.populate(text="".join(sorted(chars)))
    subsetter.subset(font)
    font.flavor = "woff2"
    buffer = io.BytesIO()
    font.save(buffer)
    data = base64.b64encode(buffer.getvalue()).decode("ascii")
    return (f"@font-face{{font-family:{FAMILY};font-weight:{FACES[face][1]};"
            f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")


def num(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Canvas:
    def __init__(self) -> None:
        self.parts: list[str] = []
        self.used: dict[str, set[str]] = {face: set() for face in FACES}
        self.css: str | None = None

    def add(self, part: str) -> None:
        self.parts.append(part)

    def text(self, x: float, y: float, s: str, size: float, fill: str, face: str = "regular",
             anchor: str = "start", tnum: bool = False, halo: bool = False) -> None:
        self.used[face].update(s)
        style = ' style="font-feature-settings:\'tnum\'"' if tnum else ""
        if halo:
            style += f' stroke="{BG}" stroke-width="5" stroke-linejoin="round" paint-order="stroke"'
        self.parts.append(
            f'<text x="{num(x)}" y="{num(y)}" font-size="{num(size)}" font-weight="{FACES[face][1]}" '
            f'fill="{fill}" text-anchor="{anchor}"{style}>{html.escape(s, quote=False)}</text>')

    def glyph(self, x: float, y: float, s: str, size: float, fill: str) -> None:
        self.parts.append(f'<text x="{num(x)}" y="{num(y)}" font-size="{num(size)}" fill="{fill}" '
                          f'font-family="{JP_STACK}">{html.escape(s, quote=False)}</text>')

    def render(self, w: float, h: float, x0: float = 0.0, x1: float | None = None) -> str:
        if self.css is None:
            self.css = "".join(font_face(face, chars) for face, chars in self.used.items() if chars)
        x1 = w if x1 is None else x1
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{num(x1 - x0)}" height="{num(h)}" '
                f'viewBox="{num(x0)} 0 {num(x1 - x0)} {num(h)}" font-family="{STACK}">'
                f'<style>{self.css}</style>'
                f'<rect x=".5" y=".5" width="{num(w - 1)}" height="{num(h - 1)}" rx="10" '
                f'fill="{BG}" stroke="{EDGE}"/>' + "".join(self.parts) + "</svg>")


def colors_for(repos: list[dict]) -> dict[str, str]:
    spare = iter(SPARE * 8)
    colors = {}
    for r in reversed(repos):
        lang = r["lang"]
        if lang not in colors:
            colors[lang] = OTHER if lang == "Other" else LANG_COLORS.get(lang) or next(spare)
    return colors


def counts(repos: list[dict]) -> list[tuple[str, int]]:
    return sorted(collections.Counter(r["lang"] for r in repos).items(), key=lambda kv: (-kv[1], kv[0]))


def area_of(r: dict) -> str:
    return AREA_OF.get(r["name"], DEFAULT_AREA)


def short(name: str, limit: int = 18) -> str:
    name = name.split("/")[-1]
    return name if len(name) <= limit else name[:limit - 1] + "…"


def groups(repos: list[dict]) -> list[tuple[str, str, list[dict]]]:
    rows = repos[:ROWS]
    out = []
    for area, color in AREAS:
        members = [r for r in rows if area_of(r) == area]
        if members:
            out.append((area, color, members))
    return out


def kanji_row(c: Canvas, left: float, right: float, top: float, size: float, room: float) -> float:
    c.add(f'<path d="M{num(left)} {num(top)}H{num(right)}" stroke="{EDGE}"/>')
    col = (right - left) / len(KANJI)
    bottom = top
    for i, (mark, title, desc) in enumerate(KANJI):
        x = left + col * i
        base = top + 16 + size
        c.glyph(x, base, mark, size, SEAL)
        tx = x + size + 12
        c.text(tx, base - 3, title, 13, INK, "semibold")
        y = base + 15
        for line in wrap(desc, "regular", 12, min(room, col - size - 16), 2):
            c.text(tx, y, line, 12, DIM)
            y += 16
        bottom = max(bottom, y - 16)
    return bottom


def node(c: Canvas, x: float, y: float, color: str, award: bool) -> None:
    if award:
        c.add(f'<circle cx="{num(x)}" cy="{num(y)}" r="11.5" fill="none" stroke="{SEAL}" stroke-width="2"/>')
    c.add(f'<circle cx="{num(x)}" cy="{num(y)}" r="6.5" fill="{color}" stroke="{BG}" stroke-width="3"/>')


def square(c: Canvas, x: float, y: float, side: float = 13) -> None:
    c.add(f'<rect x="{num(x - side / 2)}" y="{num(y - side / 2)}" width="{num(side)}" height="{num(side)}" '
          f'fill="{PANEL}" stroke="{DIM}" stroke-width="2"/>')


def labels_clash(box, boxes) -> bool:
    return any(box[0] < o[2] and o[0] < box[2] and box[1] < o[3] and o[1] < box[3] for o in boxes)


def radial(repos: list[dict]):
    W, P = 880, 32
    cx, cy, r1, r2 = 575.0, 210.0, 78.0, 160.0
    c = Canvas()
    gs = groups(repos)
    n = sum(len(members) for _, _, members in gs)

    c.text(P, P + 26, NAME, 28, INK, "semibold")
    for i, line in enumerate(ABOUT):
        c.text(P, P + 56 + 21 * i, line, 15, BODY)
    per_area = collections.Counter(area_of(r) for r in repos)
    ly = P + 122
    for area, color, _ in gs:
        c.add(f'<circle cx="{P + 6}" cy="{ly - 5}" r="5.5" fill="{color}"/>')
        c.text(P + 22, ly, area, 14, INK)
        c.text(P + 228, ly, str(per_area[area]), 13, DIM, anchor="end", tnum=True)
        ly += 28
    ly += 10
    square(c, P + 6, ly - 4.5, 10)
    c.text(P + 18, ly, "area", 12, DIM)
    kx = P + 18 + width("area", "regular", 12) + 20
    c.add(f'<circle cx="{num(kx + 5)}" cy="{ly - 4.5}" r="5" fill="{DIM}"/>')
    c.text(kx + 16, ly, "project", 12, DIM)
    kx += 16 + width("project", "regular", 12) + 20
    c.add(f'<circle cx="{num(kx + 7)}" cy="{ly - 4.5}" r="7" fill="none" stroke="{SEAL}" stroke-width="2"/>')
    c.text(kx + 20, ly, "award", 12, DIM)

    c.add(f'<circle cx="{num(cx)}" cy="{num(cy)}" r="{num(r1)}" fill="none" stroke="{RING}" stroke-dasharray="3 6"/>')
    c.add(f'<circle cx="{num(cx)}" cy="{num(cy)}" r="{num(r2)}" fill="none" stroke="{RING}" stroke-dasharray="3 6"/>')

    # Projects sit evenly around the outer ring, clockwise from the left, a quarter step off the axes
    # so that no two of them share an x position and each can own a clickable strip.
    spread = 360 / max(n, 1)
    placed, k = [], 0
    for area, color, members in gs:
        pts = []
        for r in members:
            a = math.radians(180 + spread / 4 + spread * k)
            k += 1
            pts.append((r, cx + r2 * math.cos(a), cy + r2 * math.sin(a), math.cos(a), math.sin(a)))
        ux, uy = sum(p[3] for p in pts), sum(p[4] for p in pts)
        norm = math.hypot(ux, uy) or 1.0
        placed.append((area, color, cx + r1 * ux / norm, cy + r1 * uy / norm, pts))

    lines = [f'M{num(cx)} {num(cy)}L{num(ax)} {num(ay)}' for _, _, ax, ay, _ in placed]
    lines += [f'M{num(ax)} {num(ay)}L{num(x)} {num(y)}' for _, _, ax, ay, pts in placed for _, x, y, _, _ in pts]
    c.add(f'<path d="{"".join(lines)}" stroke="{LINE}" stroke-width="1.5" fill="none"/>')
    c.add(f'<circle cx="{num(cx)}" cy="{num(cy)}" r="18" fill="{INK}" fill-opacity=".08"/>')
    c.add(f'<circle cx="{num(cx)}" cy="{num(cy)}" r="11" fill="{INK}"/>')

    nodes, boxes = [], []
    for area, color, ax, ay, pts in placed:
        square(c, ax, ay)
        c.text(ax, ay + 24, area, 12, DIM, anchor="middle", halo=True)
        for r, x, y, ux, uy in pts:
            node(c, x, y, color, r["name"] in AWARDS)
            label = short(r["name"])
            w = width(label, "semibold", 12.5)
            gap = 19 if r["name"] in AWARDS else 14
            if ux > 0.4:
                anchor, tx, ty, left = "start", x + gap, y + 4.5, x + gap
            elif ux < -0.4:
                anchor, tx, ty, left = "end", x - gap, y + 4.5, x - gap - w
            else:
                anchor, tx, left = "middle", x, x - w / 2
                ty = y - gap - 1 if uy < 0 else y + gap + 10
            nudge = -14 if uy < 0 else 14
            for _ in range(3):
                if not labels_clash((left, ty - 11, left + w, ty + 3), boxes):
                    break
                ty += nudge
            boxes.append((left, ty - 11, left + w, ty + 3))
            c.text(tx, ty, label, 12.5, INK, "semibold", anchor=anchor, halo=True)
            nodes.append((r, x))

    top = 420
    c.text(P, top - 20, NOTE, 12, DIM)
    H = kanji_row(c, P, W - P, top, 26, 220) + 26
    nodes.sort(key=lambda item: item[1])
    return c, W, H, nodes


def tree(repos: list[dict]):
    W, P = PHONE_WIDTH, 22
    c = Canvas()
    c.text(P, P + 22, NAME, 24, INK, "semibold")
    y = P + 50
    for about in ABOUT:
        for line in wrap(about, "regular", 15, W - 2 * P, 2):
            c.text(P, y, line, 15, BODY)
            y += 20
    y += 22
    rx, root = P + 7, y - 5
    c.add(f'<circle cx="{rx}" cy="{num(root)}" r="12" fill="{INK}" fill-opacity=".08"/>')
    c.add(f'<circle cx="{rx}" cy="{num(root)}" r="7" fill="{INK}"/>')
    c.text(rx + 20, y, HANDLE, 13, DIM)
    paths, last_area = [], root
    ax = rx + 26
    for area, color, members in groups(repos):
        y += 34
        ay = y - 5
        paths.append(f'M{rx} {num(last_area)}V{num(ay)}H{num(ax - 9)}')
        last_area = ay
        square(c, ax, ay)
        c.text(ax + 16, y, area, 13, DIM)
        px, last = ax + 30, ay
        for r in members:
            y += 26
            py = y - 5
            paths.append(f'M{num(ax)} {num(last + 7)}V{num(py)}H{num(px - 8)}')
            last = py - 7
            node(c, px, py, color, r["name"] in AWARDS)
            c.text(px + 16, y, short(r["name"], 32), 13, INK, "semibold")
    c.parts.insert(0, f'<path d="{"".join(paths)}" stroke="{LINE}" stroke-width="1.5" fill="none"/>')
    y += 34
    bottom = kanji_row(c, P, W - P, y, 22, 100)
    c.text(P, bottom + 30, "Tap to open the list of projects.", 12, DIM)
    H = bottom + 30 + P
    return c, W, H


def strips(c: Canvas, W: float, H: float, xs: list[float]) -> list[tuple[str, float]]:
    mids = [round((a + b) / 2, 1) for a, b in zip(xs, xs[1:])]
    cuts = ([round(xs[0] - 16, 1)] + mids + [round(xs[-1] + 16, 1)]) if xs else []
    bounds = [0.0] + cuts + [float(W)]
    return [(c.render(W, H, x0, x1), (x1 - x0) / W * 99.8) for x0, x1 in zip(bounds, bounds[1:])]


def alt_text(repos: list[dict]) -> str:
    areas = "; ".join(f"{area}: {', '.join(short(r['name']) for r in members)}"
                      for area, _, members in groups(repos))
    pillars = ". ".join(f"{title}: {desc}" for _, title, desc in KANJI)
    return (f"{NAME} ({HANDLE}), {', '.join(ABOUT)}. Map of public repositories by area, {areas}. "
            f"{pillars}.")


def build(repos: list[dict]):
    files = {"blank.svg": BLANK}
    cuts: dict[str, list[tuple[str, float]]] = {"d": [], "m": []}
    alt = alt_text(repos)
    c, W, H, nodes = radial(repos)
    xs = [x for _, x in nodes]
    if any(b - a < 18 for a, b in zip(xs, xs[1:])):
        nodes, xs = [], []
    for i, (svg, pct) in enumerate(strips(c, W, H, xs)):
        files[f"d-{i}.svg"] = svg
        cuts["d"].append((f"d-{i}.svg", pct))
    c, W, H = tree(repos)
    files["m-0.svg"] = c.render(W, H)
    cuts["m"].append(("m-0.svg", 99.8))
    links = {
        "d": [(SITE, alt)] + [(r["url"], f"{short(r['name'], 64)}: open the repository") for r, _ in nodes]
             + ([(SITE, "")] if nodes else []),
        "m": [(SITE, alt)],
    }
    return links, files, cuts


def image_url(file: str, svg: str) -> str:
    version = hashlib.sha256(svg.encode("utf-8")).hexdigest()[:10]
    return f"https://raw.githubusercontent.com/{HANDLE}/{HANDLE}/main/assets/{file}?v={version}"


def strip_row(kind: str, cuts, urls: dict[str, str], links: list[tuple[str, str]]) -> str:
    parts = []
    for (name, pct), (link, alt) in zip(cuts[kind], links):
        size = f"{pct:.3f}%" if kind == "d" else str(PHONE_WIDTH)
        parts.append(f'<a href="{link}"><picture><source media="{HIDE[kind]}" srcset="{urls["blank.svg"]}">'
                     f'<img src="{urls[name]}" width="{size}" alt="{html.escape(alt)}"></picture></a>')
    return "<p>" + "".join(parts) + "</p>"


def readme(repos: list[dict], links, cuts, urls: dict[str, str]) -> str:
    contacts = "&nbsp;&nbsp;\n  ".join(f'<a href="{url}"><code>{html.escape(label)}</code></a>'
                                       for label, url in LINKS)
    bio = BIO.read_text(encoding="utf-8").strip() + "\n\n" if BIO.exists() else ""
    return f"""{strip_row("d", cuts, urls, links["d"])}
{strip_row("m", cuts, urls, links["m"])}

{bio}<p>
  <code>~/links</code>&nbsp;&nbsp;
  {contacts}
</p>
"""


def site_data(repos: list[dict]) -> str:
    data = dict(name=NAME, handle=HANDLE, about=list(ABOUT),
                links=[dict(label=label, url=url) for label, url in LINKS],
                colors=colors_for(repos),
                repos=[dict(name=r["name"], url=r["url"], lang=r["lang"], date=r["date"], about=r["about"])
                       for r in repos])
    return json.dumps(data, ensure_ascii=False, indent=1) + "\n"


if __name__ == "__main__":
    repos = fetch_repos()
    links, files, cuts = build(repos)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("*.svg"):
        if old.name not in files:
            old.unlink()
    urls = {}
    for name, svg in files.items():
        (OUT_DIR / name).write_text(svg, encoding="utf-8")
        urls[name] = image_url(name, svg)
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(site_data(repos), encoding="utf-8")
    README.write_text(readme(repos, links, cuts, urls), encoding="utf-8")
    size = sum(len(s.encode()) for s in files.values()) / 1024
    print(f"assets: {len(files)} files, {size:.0f} KB; data: {len(repos)} repositories")
