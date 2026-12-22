"""원고(.md) → HTML 조각. 형식은 GUIDE.md"""
import html, json, os, re, figs
ROOT = os.path.dirname(os.path.abspath(__file__))
KW = set("int long bool char double void auto const struct return if else for while do break continue true false vector string pair queue stack deque priority_queue map set unordered_map greater tuple using namespace include sizeof switch case default static".split())
E = lambda s: html.escape(s, quote=False)
def inl(s):
    s = E(s); codes = []
    s = re.sub(r"`([^`]+)`", lambda m: codes.append(m.group(1)) or f"\0{len(codes)-1}\0", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[\[([\w.-]+)\|(.+?)\]\]", r'<a class="xr" href="#\1">\2</a>', s)
    return re.sub(r"\0(\d+)\0", lambda m: f"<code>{codes[int(m.group(1))]}</code>", s)
def hl(code):
    out = []
    for ln in code.split("\n"):
        c = ""
        m = re.search(r"//.*$", ln)
        if m: ln, c = ln[:m.start()], f'<i class="cm">{E(m.group(0))}</i>'
        t = "".join(f'<b class="kw">{w}</b>' if w in KW else (f'<i class="st">{E(w)}</i>' if w[:1] in "\"'" else E(w)) for w in re.findall(r'"[^"]*"|\'[^\']*\'|\w+|\W', ln))
        out.append(f"<li>{t}{c or ('' if t else '&nbsp;')}</li>")
    if len(out) > 12: out = ['<div class="g">' + "".join(out[:5]) + "</div>"] + out[5:-5] + ['<div class="g">' + "".join(out[-5:]) + "</div>"]
    return "<ol>" + "".join(out) + "</ol>"
def program(ch, name, part=None):
    src = open(f"{ROOT}/code/ch{ch}/{name}.cpp", encoding="utf-8").read().rstrip("\n").split("\n"); out = []; on = part is None
    for l in src:
        m = re.match(r"\s*//(\[|\])(\w*)", l)
        if m:
            if part: on = m.group(1) == "[" and m.group(2) == part if m.group(1) == "[" else False if on else on
            continue
        if on: out.append(l)
    if part and not out: raise SystemExit(f"ch{ch} {name}: 조각 {part} 없음")
    ind = min((len(l) - len(l.lstrip()) for l in out if l.strip()), default=0)
    return "\n".join(l[ind:] for l in out).strip("\n")
def codebox(ch, name, part, cap):
    src = program(ch, name, part); keep = " keep" if src.count("\n") < 50 else ""
    return f'<figure class="code{keep}"><figcaption><b>코드</b>{inl(cap)}</figcaption>{hl(src)}</figure>'
def table(rows, cls=""):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]; cells = [c for c in cells if not all(re.fullmatch(r":?-+:?", x) for x in c)]
    return f'<table class="{cls}"><thead><tr>' + "".join(f"<th>{inl(c)}</th>" for c in cells[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{inl(c)}</td>" for c in r) + "</tr>" for r in cells[1:]) + "</tbody></table>"
def blocks(lines, ch, st):
    """문단 · 목록 · 표 · 지시어 → HTML"""
    out = []; i = 0; n = len(lines)
    def until_end(i):
        j = i; d = 1
        while j < n:
            w = lines[j].split(" ")[0]
            if w in ("@box", "@advice", "@ex", "@fig", "@map", "@check", "@io"): d += 1
            if w == "@end":
                d -= 1
                if d == 0: return j
            j += 1
        raise SystemExit(f"ch{ch}: @end 없음 — {lines[i-1]}")
    while i < n:
        l = lines[i]; w, _, a = l.partition(" "); a = a.strip()
        if not l.strip(): i += 1; continue
        if w == "@sec":
            no, t, en = [x.strip() for x in a.split("|")]; st["secs"].append((no, t, en)); st["h"] = 0
            out.append(f'<h2 class="sec" id="s{no}"><span class="no">{no}</span>{inl(t)}<em>{E(en)}</em></h2>'); i += 1; continue
        if w == "@intro": out.append(f'<p class="intro">{inl(a)}</p>'); i += 1; continue
        if w == "##": st["h"] += 1; out.append(f'<h3><span>{st["h"]}</span>{inl(a)}</h3>'); i += 1; continue
        if w == "###": out.append(f"<h4>{inl(a)}</h4>"); i += 1; continue
        if w == "@code":
            head, _, cap = a.partition("|"); hp = head.split(); out.append(codebox(ch, hp[0], hp[1] if len(hp) > 1 else None, cap.strip())); i += 1; continue
        if w in ("@box", "@advice", "@fig", "@map", "@check", "@ex", "@io"):
            j = until_end(i + 1); body = lines[i + 1:j]
            if w == "@box": k, _, t = a.partition("|"); out.append(f'<section class="box"><h5>{inl(k.strip())}{" · " + inl(t.strip()) if t else ""}</h5>{blocks(body, ch, st)}</section>')
            elif w == "@advice": out.append(f'<aside class="adv"><b>Advice</b>{blocks(body, ch, st)}</aside>')
            elif w == "@fig":
                try: spec = json.loads("\n".join(body))
                except Exception as e: raise SystemExit(f"ch{ch} 그림 JSON 오류: {a} — {e}")
                st["fig"] += 1; out.append(f'<figure class="pic">{figs.draw(spec)}<figcaption><b>그림 {int(ch) if ch.isdigit() else ch}-{st["fig"]}</b> {inl(a)}</figcaption></figure>')
            elif w == "@io":
                p, _, q = "\n".join(body).partition("\n---\n"); out.append(f'<div class="io"><div><span>입력</span><pre>{E(p)}</pre></div><div><span>출력</span><pre>{E(q)}</pre></div></div>')
            elif w == "@map": out.append(f'<section class="map"><h3 class="plain">사이트 문제 길잡이</h3>{table([b for b in body if b.strip()], "maptab")}</section>')
            elif w == "@check": out.append(f'<section class="check"><h3 class="plain">{inl(a) or "실수 점검"}</h3>{blocks(body, ch, st)}</section>')
            else:
                st["ex"] += 1; t, _, ref = a.partition("|"); k = body.index("@sol") if "@sol" in body else len(body)
                out.append(f'<section class="ex"><h5><b>예제 {int(ch) if ch.isdigit() else ch}-{st["ex"]}</b>{inl(t.strip())}<span>{inl(ref.strip())}</span></h5>{blocks(body[:k], ch, st)}</section>')
                if k < len(body): out.append(f'<div class="sol"><h5>따라가기</h5>{blocks(body[k+1:], ch, st)}</div>')
            i = j + 1; continue
        if w.startswith("@"): raise SystemExit(f"ch{ch}: 모르는 지시어 {l}")
        if l.startswith("|"):
            j = i
            while j < n and lines[j].startswith("|"): j += 1
            out.append(table(lines[i:j])); i = j; continue
        if re.match(r"(-|\d+\.) ", l):
            tag = "ul" if l.startswith("-") else "ol"; items = []
            while i < n and re.match(r"(-|\d+\.) ", lines[i]): items.append(f"<li>{inl(re.sub(r'^(-|\d+\.) ', '', lines[i]))}</li>"); i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>"); continue
        p = []
        while i < n and lines[i].strip() and not re.match(r"(@|\||- |\d+\. |##)", lines[i]): p.append(lines[i].strip()); i += 1
        out.append(f"<p>{inl(' '.join(p))}</p>")
    return "\n".join(out)
def chapter(path):
    L = open(path, encoding="utf-8").read().split("\n"); no, t, en = [x.strip() for x in L[0][len("@chapter "):].split("|")]; lead = []; i = 1
    while not L[i].startswith("@sec"): lead.append(L[i].replace("@lead ", "")) if L[i].strip() else None; i += 1
    st = dict(secs=[], h=0, fig=0, ex=0); body = blocks(L[i:], no, st)
    return dict(no=no, title=t, en=en, lead=" ".join(lead), secs=st["secs"], body=body, figs=st["fig"], exs=st["ex"])
