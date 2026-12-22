#!/usr/bin/env python3
"""C · Python 모범 답안 검사:  python3 tools/check_lang.py 101 [102 ...]   (문제만: python3 tools/check_lang.py 101 3 5)
pK_sol.c · pK_sol.py 를 assets/cases 의 모든 테스트로 돌려 보고, 빈칸 문제는 pK_start.c · pK_start.py 가 답안에서 빈칸 줄만 다른지 본다."""
import json, os, re, subprocess, sys, tempfile, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIM = {"c": 1.0, "py": 2.0}   # 서버는 C 2초, PyPy 3초. 여기서는 넉넉히 짧게 잡아요
MARK = re.compile(r"[①②③]")
def norm(s): return "\n".join(l.rstrip() for l in s.rstrip().split("\n"))
def prep(path, ext, tmp):
    """실행 명령과 오류 메시지"""
    if ext == "py":
        r = subprocess.run([sys.executable, "-c", "import sys;compile(open(sys.argv[1],encoding='utf-8').read(),'main.py','exec')", path], capture_output=True, text=True)
        return [sys.executable, "-I", path], r.stderr.strip().split("\n")[-1]
    exe = os.path.join(tmp, "a_" + os.path.basename(path)[:-2])
    r = subprocess.run(["gcc", "-std=c11", "-O2", "-Wall", "-Wextra", "-Wno-unused-result", "-o", exe, path, "-lm"], capture_output=True, text=True)
    return [exe], r.stderr.strip()
def run_all(cmd, cases, lim):
    worst = 0
    for i, (a, b) in enumerate(cases, 1):
        s = time.time()
        try: r = subprocess.run(cmd, input=a, capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired: return f"테스트 {i}: 10초를 넘음", 10
        worst = max(worst, time.time() - s)
        if r.returncode: return f"테스트 {i}: 종료 코드 {r.returncode} {r.stderr.strip()[-200:]}", worst
        if norm(r.stdout) != norm(b): return f"테스트 {i}: 출력이 다름\n  입력 {a[:120]!r}\n  정답 {b[:80]!r}\n  출력 {r.stdout[:80]!r}", worst
    return (f"느림 {worst:.2f}초" if worst > lim else ""), worst
def main(n, only):
    d = f"{ROOT}/problems/set{n}"; bad = 0
    for k in only or range(1, len([f for f in os.listdir(d) if re.fullmatch(r"p\d+\.md", f)]) + 1):
        js = open(f"{ROOT}/assets/cases/s{n}q{k}.js", encoding="utf-8").read(); cases = json.loads(js[js.index("=[[") + 1:].rstrip().rstrip(";"))
        blank = "①" in open(f"{d}/p{k}.md", encoding="utf-8").read().split("## 시작 코드")[1].split("```")[1]
        for ext in ("c", "py"):
            w = f"set{n} p{k} {ext}"; p = f"{d}/p{k}_sol.{ext}"; msg = []
            if not os.path.exists(p): print("✗", w, "답안 없음"); bad += 1; continue
            with tempfile.TemporaryDirectory() as tmp:
                src = open(p, encoding="utf-8").read(); cmd, e = prep(p, ext, tmp); t = 0
                if e: msg.append("컴파일: " + e)
                else:
                    e, t = run_all(cmd, cases, LIM[ext])
                    if e: msg.append(e)
                if MARK.search(src): msg.append("답안에 빈칸 표시가 남음")
                if "\t" in src or not src.endswith("\n"): msg.append("탭 또는 끝 줄바꿈 없음")
                if max(map(len, src.split("\n"))) > 96: msg.append("96자를 넘는 줄")
                q = f"{d}/p{k}_start.{ext}"
                if blank != os.path.exists(q): msg.append("빈칸 문제인데 start 없음" if blank else "빈칸 문제가 아닌데 start 가 있음")
                elif blank:
                    a, b = open(q, encoding="utf-8").read().split("\n"), src.split("\n")
                    if len(a) != len(b): msg.append(f"start 와 답안의 줄 수가 다름 {len(a)} · {len(b)}")
                    else:
                        x = [i for i in range(len(a)) if a[i] != b[i]]; y = [i for i in range(len(a)) if MARK.search(a[i])]
                        if x != y or not x: msg.append(f"다른 줄 {x} 과 빈칸 줄 {y} 이 다름")
                        c2, e2 = prep(q, ext, tmp)
                        if not e2 and not run_all(c2, cases, 9)[0]: msg.append("start 가 그대로 통과함")
            print("✗ " + w + " " + " | ".join(msg) if msg else f"✓ {w} {len(cases)}개 {t:.2f}초"); bad += bool(msg)
    return bad
if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:]]; sets = [x for x in a if x >= 12 and (x == 12 or x > 100)]; only = [x for x in a if x not in sets]
    b = sum(main(n, only) for n in sets); print("모두 통과" if not b else f"문제 {b}개"); sys.exit(bool(b))
