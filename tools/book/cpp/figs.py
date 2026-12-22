"""그림 도구: JSON 명세 → SVG. 색은 CSS 변수(class)로만. 단위는 px(1px=0.75pt)."""
import html
E = lambda s: html.escape(str(s))
CLS = {"a": "fa", "b": "fb", "c": "fc", "x": "fx", "#": "fw", "": "f0"}
def T(x, y, s, c="t", an="middle"): return f'<text x="{x:.1f}" y="{y:.1f}" class="{c}" text-anchor="{an}">{E(s)}</text>'
def R(x, y, w, h, c="f0"): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" class="{c}"/>'
def wd(s): return sum(9.6 if ord(c) > 0x2000 else 5.9 for c in str(s))
def ink(m): return "tw" if m in ("a", "#") else "t"
def grid(f):
    rows = f["rows"]; rows = [r.split() if " " in r else list(r) for r in rows]
    n, m = len(rows), max(map(len, rows)); s = f.get("size", 24); mk = f.get("mark", {}); ix = f.get("idx", False); o = 16 if ix else 1
    out = []
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            k = mk.get(f"{i},{j}", "#" if v == "#" else ""); out.append(R(o + j * s, o + i * s, s, s, CLS[k]))
            if v not in "#._": out.append(T(o + j * s + s / 2, o + i * s + s / 2 + 3.8, v, ink(k)))
    b = f.get("base", 0)
    if ix:
        out += [T(o + j * s + s / 2, o - 5, j + b, "ti") for j in range(m)] + [T(o - 5, o + i * s + s / 2 + 3, i + b, "ti", "end") for i in range(n)]
    for a in f.get("arrows", []):
        (r1, c1), (r2, c2) = a[0], a[1]; p = lambda r, c: (o + c * s + s / 2, o + r * s + s / 2); x1, y1 = p(r1, c1); x2, y2 = p(r2, c2); out.append(line(x1, y1, x2, y2, True, 5))
    return out, o + m * s + 1, o + n * s + 1
def line(x1, y1, x2, y2, arrow=False, cut=0, c="ln"):
    d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5 or 1; ux, uy = (x2 - x1) / d, (y2 - y1) / d
    x1, y1, x2, y2 = x1 + ux * cut, y1 + uy * cut, x2 - ux * cut, y2 - uy * cut; o = f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{c}"/>'
    if arrow: o += f'<path d="M{x2:.1f} {y2:.1f}L{x2 - ux * 7 - uy * 3.2:.1f} {y2 - uy * 7 + ux * 3.2:.1f}L{x2 - ux * 7 + uy * 3.2:.1f} {y2 - uy * 7 - ux * 3.2:.1f}Z" class="{c}h"/>'
    return o
def array(f):
    v = f["v"]; mk = f.get("mark", {}); s = f.get("size") or max(24, max((wd(x) for x in v), default=0) + 10); lab = f.get("label", ""); L = wd(lab) + 10 if lab else 1; out = []; top = 14 if f.get("idx") else 1
    if lab: out.append(T(L - 7, top + 16, lab, "ts", "end"))
    for i, x in enumerate(v):
        k = mk.get(str(i), ""); out.append(R(L + i * s, top, s, 24, CLS[k])); out.append(T(L + i * s + s / 2, top + 16, "" if x in ("_", ".") else x, ink(k)))
        if f.get("idx"): out.append(T(L + i * s + s / 2, top - 4, i + f.get("base", 0), "ti"))
    h = top + 25; p = f.get("ptr", {}); by = {}
    for name, i in p.items(): by.setdefault(i, []).append(name)
    for i, ns in by.items():
        x = L + i * s + s / 2; out.append(line(x, h + 13, x, h + 2, True)); out.append(T(x, h + 23, " · ".join(ns), "ts"))
    return out, L + len(v) * s + 1, h + (28 if p else 1)
def graph(f):
    N = {str(k): (a[0] * 46 + 16, a[1] * 42 + 16) for k, a in f["nodes"].items()}; mk = f.get("mark", {}); tg = f.get("tag", {}); out = []; r = 12
    for e in f.get("edges", []):
        a, b = N[str(e[0])], N[str(e[1])]; hot = len(e) > 3 and e[3]; out.append(line(*a, *b, f.get("dir", False), r, "lh" if hot else "ln"))
        if len(e) > 2 and e[2] not in ("", None):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; w = wd(e[2]) + 5; out.append(R(mx - w / 2, my - 6.5, w, 13, "bg")); out.append(T(mx, my + 3.5, e[2], "ts"))
    for k, (x, y) in N.items():
        m = mk.get(k, ""); out.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="{CLS[m]}"/>'); out.append(T(x, y + 3.8, k, ink(m)))
        if k in tg: out.append(T(x + r + 2, y - r + 3, tg[k], "tg", "start"))
    W = max(x for x, _ in N.values()) + 16; H = max(y for _, y in N.values()) + 14
    if tg: W += max(wd(t) for t in tg.values())
    return out, W, H
def tree(f):
    kids = {str(k): [str(c) for c in v] for k, v in f["kids"].items()}; pos = {}; nx = [0]
    def go(u, d):
        cs = [c for c in kids.get(u, []) if c != "-"]
        if not cs: pos[u] = [nx[0], d]; nx[0] += 1; return
        for c in cs: go(c, d + 1)
        pos[u] = [sum(pos[c][0] for c in cs) / len(cs), d]
        if len(cs) == 1: pos[u][0] += 0
    go(str(f["root"]), 0); g = dict(f, nodes={k: [p[0] * f.get("gap", .85), p[1]] for k, p in pos.items()}, edges=[[u, c, f.get("w", {}).get(f"{u}-{c}", "")] for u in kids for c in kids[u] if c != "-"]); return graph(g)
def stack(f):
    v = f["v"]; w = max([34] + [wd(x) + 14 for x in v]); mk = f.get("mark", {}); n = max(len(v), f.get("n", len(v))); out = [f'<path d="M1 1V{n * 20 + 3}H{w + 5}V1" class="ln nf"/>']
    for i, x in enumerate(v): k = mk.get(str(i), ""); y = (n - 1 - i) * 20 + 1; out.append(R(3, y, w, 20, CLS[k])); out.append(T(3 + w / 2, y + 14, x, ink(k)))
    return out, w + 7, n * 20 + 5
def table(f):
    rows = [f["head"]] + f["rows"] if f.get("head") else f["rows"]; hd = 1 if f.get("head") else 0; mk = f.get("mark", {}); W = [max(wd(r[j]) if j < len(r) else 0 for r in rows) + 12 for j in range(max(map(len, rows)))]; W = [max(w, 24) for w in W]; out = []
    for i, r in enumerate(rows):
        x = 1
        for j, v in enumerate(r):
            head = (hd and i == 0) or (f.get("side") and j == 0); k = mk.get(f"{i - hd},{j}", ""); out.append(R(x, 1 + i * 21, W[j], 21, "fh" if head and not k else CLS[k])); out.append(T(x + W[j] / 2, 15 + i * 21, v, "ts" if head else ink(k))); x += W[j]
    return out, sum(W) + 2, len(rows) * 21 + 2
def flow(f):
    x = 1; out = []; mk = f.get("mark", {})
    for i, v in enumerate(f["v"]):
        w = wd(v) + 18; k = mk.get(str(i), ""); out.append(R(x, 1, w, 26, CLS[k])); out.append(T(x + w / 2, 18, v, ink(k))); x += w
        if i < len(f["v"]) - 1: out.append(line(x + 3, 14, x + 17, 14, True)); x += 20
    return out, x + 1, 28
def span(f):
    L = max(wd(i[0]) for i in f["items"]) + 8; mx = f["max"]; u = f.get("unit", min(26, 330 / mx)); out = []
    for i, it in enumerate(f["items"]):
        y = 2 + i * 19; k = it[3] if len(it) > 3 else ""; out.append(T(L - 6, y + 11, it[0], "ts", "end")); out.append(R(L + it[1] * u, y, (it[2] - it[1]) * u, 14, CLS[k]))
        if len(it) > 4: out.append(T(L + (it[1] + it[2]) / 2 * u, y + 10.5, it[4], ink(k)))
    y = 4 + len(f["items"]) * 19; out.append(line(L, y, L + mx * u, y)); st = f.get("tick", 1)
    for t in range(0, mx + 1, st): out.append(line(L + t * u, y, L + t * u, y + 3)); out.append(T(L + t * u, y + 13, t, "ti"))
    return out, L + mx * u + 8, y + 16
KIND = dict(grid=grid, array=array, graph=graph, tree=tree, stack=stack, table=table, flow=flow, span=span)
def draw(f, maxw=455):
    if f["t"] == "row":
        parts = [KIND[i["t"]](i) for i in f["items"]]; caps = f.get("caps", []); gap = f.get("gap", 26); body = []; x = 0; y = 0; rowh = 0; W = 0
        for k, (o, w, h) in enumerate(parts):
            cw = max(w, wd(caps[k]) + 4 if k < len(caps) else 0)
            if x and x + cw > maxw: x = 0; y += rowh + 16; rowh = 0
            ox = x + (cw - w) / 2; body.append(f'<g transform="translate({ox:.1f},{y:.1f})">' + "".join(o) + "</g>")
            if k < len(caps): body.append(T(x + cw / 2, y + h + 13, caps[k], "ts"))
            rowh = max(rowh, h + (18 if caps else 0)); x += cw + gap; W = max(W, x - gap)
        H = y + rowh
    else: o, W, H = KIND[f["t"]](f); body = o
    sc = min(1, maxw / W); return f'<svg class="fig" width="{W * sc:.1f}" height="{H * sc:.1f}" viewBox="0 0 {W:.1f} {H:.1f}" role="img">' + "".join(body) + "</svg>"
