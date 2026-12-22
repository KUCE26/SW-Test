#!/usr/bin/env python3
"""python3 check_ms.py 01 [02 …]"""
import glob, os, re, subprocess, sys, tempfile, unicodedata
import lib
R = lib.ROOT; bad = 0
def B(m):
    global bad; bad += 1; print("✗", m)
w = lambda s: sum(2 if unicodedata.east_asian_width(c) in "WFA" and ord(c) > 0x7f else 1 for c in s)
for no in sys.argv[1:]:
    p = f"{R}/ms/ch{no}.md"; src = open(p, encoding="utf-8").read(); c = lib.chapter(p)
    for f in sorted(glob.glob(f"{R}/code/ch{no}/*.cpp")):
        n = os.path.basename(f)[:-4]
        with tempfile.TemporaryDirectory() as d:
            r = subprocess.run(["g++", "-std=c++17", "-O2", "-Wall", "-Wextra", "-o", d + "/a", f], capture_output=True, text=True)
            if r.stderr.strip(): B(f"ch{no} {n}: 컴파일 경고/오류\n{r.stderr[:500]}")
            if r.returncode: continue
            for e in ("in", "out"):
                if not os.path.exists(f"{f[:-4]}.{e}"): B(f"ch{no} {n}.{e} 없음")
            try: o = subprocess.run([d + "/a"], stdin=open(f[:-4] + ".in"), capture_output=True, text=True, timeout=5)
            except Exception as e: B(f"ch{no} {n}: 실행 {type(e).__name__}"); continue
            z = lambda s: [l.rstrip() for l in s.rstrip().split("\n")]
            if o.returncode or z(o.stdout) != z(open(f[:-4] + ".out", encoding="utf-8").read()): B(f"ch{no} {n}: 출력 다름\n{o.stdout[:300]}")
        if not re.search(rf"^@code {n}\b", src, re.M): B(f"ch{no} {n}.cpp 를 원고에서 쓰지 않음")
    for m in re.finditer(r"^@code (\S+)(?: (\w+))? *\|", src, re.M):
        for l in lib.program(no, m.group(1), m.group(2)).split("\n"):
            if w(l) > 68: B(f"ch{no} {m.group(1)}: {w(l)}칸 — {l.strip()[:50]}")
        if "bits/stdc++" in lib.program(no, m.group(1)): B(f"ch{no} {m.group(1)}: bits/stdc++.h")
    if not c["body"].rstrip().endswith("</section>") or "@map" not in src: B(f"ch{no}: 마지막이 @map 이 아님")
    if "@check" not in src: B(f"ch{no}: @check 없음")
    d = lib.ROOT + ("/../../../problems/set12" if no == "00" else f"/../../../problems/set1{no}")
    if no.isdigit():
        for k in range(1, 9 if no == "00" else 11):
            t = open(f"{d}/p{k}.md", encoding="utf-8").readline().lstrip("# ").strip()
            if not re.search(rf"^\| {int(no)}-{k} \| {re.escape(t)} \|", src, re.M): B(f"ch{no} @map: {int(no)}-{k} 「{t}」 줄이 없거나 이름이 다름")
    prose = re.sub(r"@fig.*?@end|@code.*|@io.*?@end", "", src, flags=re.S if False else 0); prose = re.sub(r"(?s)@fig .*?\n@end", "", src); prose = re.sub(r"(?s)@io.*?\n@end", "", prose)
    for l in prose.split("\n"):
        if re.search(r"(해요|어요|아요|예요|이에요|습니다|세요|니다)[.\s」)]*$", l.strip()): B(f"ch{no} 말투: {l.strip()[-40:]}")
    L = len(re.sub(r"\s", "", re.sub(r"(?m)^@code.*$", "", prose))); print(f"ch{no}: 글 {L}자, 절 {len(c['secs'])}, 그림 {c['figs']}, 예제 {c['exs']}")
    if not 3700 <= L <= 9000: B(f"ch{no}: 글 {L}자")
    if c["figs"] < 4: B(f"ch{no}: 그림 {c['figs']}개")
print("통과" if not bad else f"실패 {bad}개"); sys.exit(bool(bad))
