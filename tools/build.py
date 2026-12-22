"""문제 원본(problems/setN/pK.md · pK_sol.cpp · pK_tests.txt) → assets/problems.js

사용법:  python3 tools/build.py
- 모범 답안을 모든 테스트 입력으로 실행해 기대 출력을 만든다 (tools/verify.py 와 같은 규칙).
- 문제 설명(md)의 출력 예시가 실제 실행 결과와 같은지 확인한다.
- 문제 설명을 HTML로 바꿔 assets/problems.js 에 window.BP_PROBLEMS 로 넣는다.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from langs import norm, run as run_lang, sol_path  # noqa: E402

# 세트 정보는 problems/setN/meta.json 에 있다 (label·title·sub·lead·slots·scored·lang·swea).
# 유형별 단원(101번부터)에는 핵심 정리 concept.md 도 있다 (언제 쓰나요 · 기본 코드 틀 · 자주 하는 실수).
# 기초프로그래밍과 기록 저장 이름을 함께 쓰므로 세트 번호가 겹치면 안 된다: 새 세트는 101번부터 붙인다.

def set_meta(n):
    d = os.path.join(ROOT, "problems", f"set{n}")
    m = json.load(open(os.path.join(d, "meta.json"), encoding="utf-8"))
    m.setdefault("lang", "cpp")
    m.setdefault("level", 0)
    m["count"] = len([f for f in os.listdir(d) if re.fullmatch(r"p\d+\.md", f)])
    return m


def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    return text


def md_to_html(body):
    """문제 md 본문(제목 아래) → HTML. 제목(##), 번호 목록, 코드 블록, 문단만 쓴다."""
    out = []
    lines = body.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            lang = line[3:].strip()
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].startswith("```"):
                buf.append(lines[j])
                j += 1
            cls = f' class="lang-{lang}"' if lang in ("python", "c", "cpp") else ""
            out.append(f"<pre{cls}><code>{html.escape(chr(10).join(buf))}</code></pre>")
            i = j + 1
            continue
        if line.startswith("## "):
            out.append(f"<h3>{inline(line[3:].strip())}</h3>")
            i += 1
            continue
        if re.match(r"^\d+\. ", line):
            items = []
            first = int(line.split(".", 1)[0])
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                items.append(f"<li>{inline(re.sub(r'^\d+\. ', '', lines[i]))}</li>")
                i += 1
            # 번호 목록 사이에 - 목록이 끼면 목록이 둘로 나뉘므로, 뒤 목록은 md 에 적힌 번호부터 이어서 센다
            start = f' start="{first}"' if first != 1 else ""
            out.append(f"<ol{start}>" + "".join(items) + "</ol>")
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if line.strip() == "":
            i += 1
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(("## ", "```", "- ")) and not re.match(r"^\d+\. ", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def split_sections(md):
    """md → {title, story, sections:[(heading, text)]}"""
    title, rest = md.split("\n", 1)
    title = title.lstrip("# ").strip()
    parts = re.split(r"^## ", rest.strip(), flags=re.M)
    story = parts[0].strip()
    secs = []
    for p in parts[1:]:
        h, _, body = p.partition("\n")
        secs.append((h.strip(), body.strip()))
    return title, story, secs


def build_concept(n):
    """concept.md → {when, code, miss} (없으면 None)"""
    p = os.path.join(ROOT, "problems", f"set{n}", "concept.md")
    if not os.path.exists(p):
        return None
    secs = dict(split_sections("# 핵심 정리\n\n" + open(p, encoding="utf-8").read().strip())[2])
    code = re.search(r"```(?:cpp)?\n(.*?)```", secs["기본 코드 틀"], re.S).group(1).rstrip("\n")
    return {"when": md_to_html(secs["언제 쓰나요"]), "code": code, "miss": md_to_html(secs["자주 하는 실수"])}


def build_problem(n, k, meta):
    d = os.path.join(ROOT, "problems", f"set{n}")
    md = open(f"{d}/p{k}.md", encoding="utf-8").read().strip()
    lang = meta["lang"]
    sp = sol_path(n, k, lang)
    sol = open(sp, encoding="utf-8").read().strip()

    def run(inp):
        out, err = run_lang(sp, inp, lang)
        if err:
            raise RuntimeError(f"{sp}: {err}")
        return out
    tests = [t if t.endswith("\n") else t + "\n" for t in open(f"{d}/p{k}_tests.txt", encoding="utf-8").read().split("=====\n")]
    tests = [t for t in tests if t.strip()] or ["\n"]   # 입력이 없는 문제는 빈 입력 하나로 채점

    title, story, secs = split_sections(md)
    starter = ""
    tips = ""
    examples = []
    instr_html = ""
    cur_in = None
    for h, body in secs:
        if h == "시작 코드":
            m = re.search(r"```(?:python|c|cpp)\n(.*?)```", body, re.S)
            starter = m.group(1).rstrip("\n") + "\n" if m else ""
        elif h == "지시사항":
            instr_html = md_to_html(body)
        elif h.startswith("입력 예시"):
            cur_in = re.search(r"```\n?(.*?)```", body, re.S).group(1)
        elif h.startswith("출력 예시"):
            out = re.search(r"```\n?(.*?)```", body, re.S).group(1)
            examples.append({"in": cur_in, "out": norm(out)})
        elif h == "Tips":
            tips = md_to_html(body)

    # 예시 출력이 모범 답안 실행 결과와 같은지 확인
    for i, ex in enumerate(examples, 1):
        inp = ex["in"] if ex["in"].endswith("\n") else ex["in"] + "\n"
        got = run(inp)
        if got != ex["out"]:
            raise SystemExit(f"set{n} p{k} 예시 {i} 불일치\n기대: {ex['out']!r}\n실행: {got!r}")

    cases = [[t, run(t)] for t in tests]
    if not starter:
        starter = "#include <iostream>\nusing namespace std;\n\nint main() {\n    \n    return 0;\n}\n"
    return {
        "id": f"s{n}q{k}",
        "no": k,
        "title": title,
        "slot": meta["slots"][k - 1][0],
        "lesson": meta["slots"][k - 1][1],
        "story": md_to_html(story),
        "instructions": instr_html,
        "examples": examples,
        "tips": tips,
        "starter": starter,
        "solution": sol,
        "cases": cases,
    }


def main():
    sets = []
    total_cases = 0
    dirs = sorted(int(x[3:]) for x in os.listdir(os.path.join(ROOT, "problems")) if re.fullmatch(r"set\d+", x))
    metas = {n: set_meta(n) for n in dirs}
    for n in dirs:
        meta = metas[n]
        probs = [build_problem(n, k, meta) for k in range(1, meta["count"] + 1)]
        total_cases += sum(len(p["cases"]) for p in probs)
        sets.append({"n": n, "label": meta["label"], "title": meta["title"], "sub": meta["sub"], "lead": meta["lead"],
                     "scored": meta.get("scored", False),
                     "lang": meta["lang"], "level": meta["level"], "swea": meta.get("swea", []), "concept": build_concept(n),
                     "problems": probs})
        print(f"set{n}: {meta['count']}문제, 테스트 {sum(len(p['cases']) for p in probs)}개")
    data = {"sets": sets}
    js = "/* tools/build.py 가 problems/ 에서 만든 파일 — 직접 고치지 말고 problems/ 를 고친 뒤 다시 빌드하세요 */\nwindow.BP_PROBLEMS = " + json.dumps(data, ensure_ascii=False) + ";\n"
    out = os.path.join(ROOT, "assets", "problems.js")
    open(out, "w", encoding="utf-8").write(js)
    print(f"→ {out} ({len(js)//1024} KB, 테스트 {total_cases}개)")
    # 브라우저 캐시(GitHub Pages 는 10분) 때문에 옛 파일이 쓰이지 않도록 html 의 ?v= 를 올린다
    import time
    v = str(int(time.time()))
    for f in ("index.html", "practice.html"):
        hp = os.path.join(ROOT, f)
        h = open(hp, encoding="utf-8").read()
        h = re.sub(r"(assets/[a-z]+\.(?:css|js))\?v=\d+", lambda m: m.group(1) + "?v=" + v, h)
        open(hp, "w", encoding="utf-8").write(h)
    print(f"html ?v={v}")


if __name__ == "__main__":
    main()
