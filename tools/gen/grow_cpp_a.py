#!/usr/bin/env python3
"""set151~155 채점 입력을 30개로 늘린다.  python3 gen/grow_cpp_a.py
결과: problems/set15N/more/pK.json = [[입력, 정답], …]. 앞쪽은 pK_tests.txt 의 입력 그대로.
grow.py 와 같은 규칙(크기 섞기, 2500자 이하, 한 답으로 쏠리지 않게, ASan 확인)."""
import collections, importlib, json, os, random, subprocess, sys, time
sys.dont_write_bytecode = True
GEN = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(GEN)); sys.path.insert(0, GEN)
TMP = "/tmp/cp1/grow"; TOTAL = 30; CAP = TOTAL // 2
def norm(s): return "\n".join(l.rstrip() for l in s.split("\n")).rstrip("\n")
def run(b, x, t=5):
    s = time.time(); r = subprocess.run([b], input=x, capture_output=True, text=True, timeout=t)
    assert not r.returncode and not r.stderr, (b, r.returncode, r.stderr[:400], x[:300])
    return norm(r.stdout), time.time() - s
def main():
    os.makedirs(TMP, exist_ok=True); slowest = 0; total = 0
    for n in range(151, 156):
        g = importlib.import_module(f"gen{n}"); od = f"{ROOT}/problems/set{n}/more"; os.makedirs(od, exist_ok=True)
        for k in range(1, 7):
            src = f"{ROOT}/problems/set{n}/p{k}_sol.cpp"; a, d = f"{TMP}/s{n}_{k}", f"{TMP}/d{n}_{k}"
            subprocess.run(["g++", "-std=c++17", "-O2", "-o", a, src], check=True)
            subprocess.run(["g++", "-std=c++17", "-g", "-O1", "-fsanitize=address,undefined", "-fno-sanitize-recover=all", "-o", d, src], check=True)
            old = [x if x.endswith("\n") else x + "\n" for x in open(f"{ROOT}/problems/set{n}/p{k}_tests.txt", encoding="utf-8").read().split("=====\n")]
            cases, seen, dist = [], set(), collections.Counter()
            def add(x, o): cases.append([x, o]); seen.add(norm(x)); dist[o] += 1
            for x in old:
                g.check(k, x); add(x, run(a, x)[0])
            extra = TOTAL - len(cases)
            want = {"s": round(extra * .40), "m": round(extra * .35)}; want["l"] = extra - want["s"] - want["m"]
            rng = random.Random(20261222 * 1000 + n * 100 + k)
            for size in ("s", "m", "l", "any"):
                got = tries = 0
                while len(cases) < TOTAL and (size == "any" or got < want[size]) and tries < 2000:
                    tries += 1
                    x = g.make(k, rng.choice("sml") if size == "any" else size, rng)
                    if norm(x) in seen or len(x) > 2500: continue
                    g.check(k, x); o, dt = run(a, x)
                    if dist[o] >= CAP: continue
                    slowest = max(slowest, dt); add(x, o); got += 1
            for x, o in cases: assert run(d, x, 30)[0] == o
            top = dist.most_common(1)[0][1]
            if len(cases) < TOTAL or top > len(cases) / 2: print(f"set{n} p{k}: 개수 {len(cases)}, 최다 답 {top}")
            total += len(cases)
            json.dump(cases, open(f"{od}/p{k}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("입력", total, "최장 시간 %.3f" % slowest)
if __name__ == "__main__": main()
