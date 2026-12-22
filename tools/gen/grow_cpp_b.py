#!/usr/bin/env python3
"""set156~160 채점 입력을 30개로 늘린다.  python3 gen/grow_cpp_b.py [156 ...]
결과: problems/setN/more/pK.json = [[입력, 정답], …]. 앞쪽은 pK_tests.txt 의 입력 그대로.
gen/genN.py: make(k, size, rng), check(k, 입력) = 범위·형식 assert, ref(k, 입력) = p4~p6 단순 풀이(줄 목록)."""
import collections, importlib, json, os, random, subprocess, sys
GEN = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(GEN))
sys.path.insert(0, GEN); sys.dont_write_bytecode = True
TOTAL, CAP, TMP = 30, 14, "/tmp/tg_b"
norm = lambda s: "\n".join(l.rstrip() for l in s.split("\n")).rstrip("\n")

def cc(src, out, san=False):
    flags = ["-g", "-O1", "-fsanitize=address,undefined", "-fno-sanitize-recover=all"] if san else ["-O2"]
    subprocess.run(["g++", "-std=c++17", *flags, "-o", out, src], check=True, capture_output=True)

def run(b, x, t=5):
    r = subprocess.run([b], input=x, capture_output=True, text=True, timeout=t)
    assert not r.returncode and not r.stderr, (b, x[:300], r.stderr[:400])
    return norm(r.stdout)

def solve(n, k):
    g = importlib.import_module(f"gen{n}")
    d = f"{ROOT}/problems/set{n}"
    a, s = f"{TMP}/a{n}_{k}", f"{TMP}/s{n}_{k}"
    cc(f"{d}/p{k}_sol.cpp", a); cc(f"{d}/p{k}_sol.cpp", s, True)
    old = [x if x.endswith("\n") else x + "\n" for x in open(f"{d}/p{k}_tests.txt", encoding="utf-8").read().split("=====\n")]
    cases, seen, dist = [], set(), collections.Counter()
    def add(x, o):
        g.check(k, x)
        assert len(x) <= 2500, (n, k, len(x))
        assert run(s, x, 30) == o
        if k >= 4: assert norm("\n".join(g.ref(k, x))) == o, ("단순 풀이 불일치", n, k, x, o, g.ref(k, x))
        cases.append([x, o]); seen.add(norm(x)); dist[o] += 1
    for x in old: add(x, run(a, x))
    rng = random.Random(20261222 * 1000 + n * 100 + k)
    for tries in range(6000):
        if len(cases) >= TOTAL: break
        x = g.make(k, "sml"[len(cases) % 3], rng)
        if norm(x) in seen or len(x) > 2500: continue
        o = run(a, x)
        if dist[o] >= CAP: continue
        add(x, o)
    od = f"{ROOT}/problems/set{n}/more"; os.makedirs(od, exist_ok=True)
    json.dump(cases, open(f"{od}/p{k}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    top = dist.most_common(1)[0][1] / len(cases)
    print(f"set{n} p{k}: {len(cases)}개, 최다 답 {top:.2f}, 최대 {max(len(c[0]) for c in cases)}자" + (" <-- 확인" if len(cases) < TOTAL or top > .5 else ""), flush=True)

if __name__ == "__main__":
    os.makedirs(TMP, exist_ok=True)
    for n in [int(a) for a in sys.argv[1:]] or range(156, 161):
        for k in range(1, 7): solve(n, k)
