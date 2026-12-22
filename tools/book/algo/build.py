#!/usr/bin/env python3
"""python3 build.py [--theme a|b] [--only 06] [--out 이름]  → out/*.pdf"""
import argparse, glob, json, os, re, sys
import lib
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(); ap.add_argument("--theme", default="a"); ap.add_argument("--only"); ap.add_argument("--out", default="book"); A = ap.parse_args()
R = lib.ROOT
TH = {"a": dict(cloth="#26272c", clink="#efe6d8", foil="#cdb27a", ac="#8a1f33", l="#f3dfe2"), "b": dict(cloth="#4a2e22", clink="#f3e8d8", foil="#cdb27a", ac="#6f3d28", l="#f0e2d8")}[A.theme]
num = lambda s: str(int(s)) if s.isdigit() else s
def fonts():
    o = []
    for fam, d, ws in (("Noto Serif KR", "noto-serif-kr", ["700", "900"]), ("Bodoni Moda", "bodoni-moda", ["400", "500", "600", "700", "400-italic", "500-italic"]), ("JetBrains Mono", "jetbrains-mono", ["400", "700"])):
        for w in ws:
            p = f"node_modules/@fontsource/{d}/{w}.css"
            if os.path.exists(f"{R}/{p}"): o.append(f'<link rel="stylesheet" href="{p}">')
            else: print("글꼴 없음", p)
    return "".join(o)
SEAL = '<svg viewBox="0 0 200 200" fill="none" stroke="var(--foil)"><circle cx="100" cy="100" r="96" stroke-width="1.6"/><circle cx="100" cy="100" r="90" stroke-width=".8"/>' + "".join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke-width="{w}"/>' for a, b, w in [((100, 48), (64, 92), 2.6), ((100, 48), (136, 92), 1.2), ((64, 92), (44, 138), 1.2), ((64, 92), (84, 138), 2.6), ((136, 92), (116, 138), 1.2), ((136, 92), (156, 138), 1.2)]) + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" stroke-width="1.8" fill="{f}"/>' for x, y, r, f in [(100, 48, 11, "var(--foil)"), (64, 92, 11, "var(--foil)"), (136, 92, 11, "var(--cloth)"), (44, 138, 10, "var(--cloth)"), (84, 138, 10, "var(--foil)"), (116, 138, 10, "var(--cloth)"), (156, 138, 10, "var(--cloth)")]) + "</svg>"
def cover(cls=""):
    s = SEAL if not cls else SEAL.replace("var(--cloth)", "#fff")
    return f'<section class="cover {cls}"><div class="kk">DATA STRUCTURES &amp; ALGORITHMS</div><div class="seal">{s}</div><h1>자료구조<br>알고리즘</h1><div class="plus">C++</div><div class="en">for the SW Coding Test</div><div class="bd"><span>개념서 · A형</span></div><div class="by">박주언 지음</div><div class="im">KUCE26{"<br><br>2026.12 · 초판" if cls else ""}</div></section>'
def opener(c, pg, info):
    secs = "".join(f'<a class="row" href="#s{n}"><i>{n}</i><span>{t}</span><u>{pg.get("s"+n,"")}</u></a>' for n, t, _ in c["secs"]); i = info.get(c["no"], {})
    right = "".join(f'<div class="row"><i>{k}</i><span>{v}</span></div>' for k, v in i.get("right", [])); foot = "".join(f"<div><b>{a}</b>{b}</div>" for a, b in i.get("foot", []))
    return f'<section class="open" id="c{c["no"]}"><div class="top"><div class="k"><span>CHAPTER</span><span>{i.get("k","")}</span></div><div class="n">{num(c["no"])}</div><h1>{c["title"]}</h1><div class="e">{c["en"]}</div></div><div class="bot"><div><h6>이 장의 절</h6>{secs}</div><div><h6>{i.get("rt","사이트 문제")}</h6>{right}<p class="lead">{lib.inl(c["lead"])}</p></div></div><div class="foot">{foot}</div></section>'
def html(chs, pg, info):
    hb = "border-bottom:.8pt solid #1b1a19;vertical-align:bottom;height:12mm;margin-bottom:6mm;padding-bottom:"
    pc = "".join(f'@page p{c["no"]}{{@top-left{{content:"{num(c["no"])}";font:600 13pt "Bodoni Moda";color:{TH["ac"]};width:22mm;text-align:left;{hb}2.4mm}}@top-center{{content:"{c["title"]}";font:8pt "Pretendard Variable";color:#5b5853;width:132mm;text-align:left;text-indent:{-13 if len(num(c["no"])) < 2 else -11}mm;{hb}2.9mm}}@top-right{{content:"{"부록" if c["no"]=="A" else "개념"}";font:600 7.4pt "Pretendard Variable";letter-spacing:.2em;color:{TH["ac"]};width:22mm;text-align:right;{hb}2.9mm}}}}.p{c["no"]}{{page:p{c["no"]}}}' for c in chs)
    st = f':root{{--cloth:{TH["cloth"]};--clink:{TH["clink"]};--foil:{TH["foil"]};--ac:{TH["ac"]};--ac-l:{TH["l"]}}}{pc}'
    fm = "" if A.only else open(f"{R}/ms/front.html", encoding="utf-8").read().replace("{{TOC}}", toc(chs, pg))
    body = "".join(opener(c, pg, info) + f'<section class="ch p{c["no"]}"><div class="flow">{c["body"]}</div></section>' for c in chs)
    bk = "" if A.only else open(f"{R}/ms/back.html", encoding="utf-8").read()
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>자료구조 · 알고리즘 — 개념서 A형</title>{fonts()}<link rel="stylesheet" href="book.css"><style>{st}</style></head><body><div style="position:absolute;opacity:0;font:600 1pt \'Bodoni Moda\'">0123456789</div>{cover()}{cover("inner")}{fm}{body}{bk}</body></html>'
def toc(chs, pg):
    return "".join(f'<div class="toc"><div class="n">{num(c["no"])}</div><div><a class="t" href="#c{c["no"]}" style="display:block">{c["title"]}<em>{c["en"]}</em><u>{pg.get("c"+c["no"],"")}</u></a><div class="s">' + "".join(f'<a href="#s{n}"><i>{n}</i>{t}<u>{pg.get("s"+n,"")}</u></a>' for n, t, _ in c["secs"]) + "</div></div></div>" for c in chs)
def dests(pdf):
    from pypdf import PdfReader
    r = PdfReader(pdf); d = {}
    for k, v in r.named_destinations.items():
        try: d[k.lstrip("/")] = r.get_destination_page_number(v) + 1
        except Exception: pass
    return d, len(r.pages)
fs = sorted(glob.glob(f"{R}/ms/ch*.md"));
if A.only: fs = [f for f in fs if re.search(r"ch(\w+)\.md", f).group(1) in A.only.split(",")]
chs = [lib.chapter(f) for f in fs]; info = json.load(open(f"{R}/ms/info.json", encoding="utf-8")); pg = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--allow-file-access-from-files"]); page = b.new_page()
    for k in range(3):
        hp = f"{R}/_{A.out}.html"; open(hp, "w", encoding="utf-8").write(html(chs, pg, info)); page.goto("file://" + hp); page.evaluate("document.fonts.ready.then(()=>1)")
        out = f"{R}/out/{A.out}.pdf"; page.pdf(path=out, prefer_css_page_size=True, print_background=True, tagged=True, outline=True); d, n = dests(out)
        if d == pg: break
        pg = d
    b.close()
print(out, n, "쪽", {c["no"]: (c["figs"], c["exs"]) for c in chs})
