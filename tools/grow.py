#!/usr/bin/env python3
"""문제마다 채점 입력을 50개로 늘린다.  python3 grow.py [101 102 ... 12] [--nosan]
결과: problems/setN/more/pK.json = [[입력, 정답], …]. 앞쪽은 지금 있는 입력 그대로."""
import collections, concurrent.futures as cf, importlib, json, os, random, subprocess, sys, time

TOOLS = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(TOOLS)
sys.path.insert(0, os.path.join(TOOLS, "gen"))
sys.dont_write_bytecode = True
from big import BIG
from verify import verify
TMP = "/tmp/tg/bin"
TOTAL = 50

def prob_dir(n):
    return f"{ROOT}/problems/set{n}"

def norm(s):
    return "\n".join(l.rstrip() for l in s.split("\n")).rstrip("\n")

def cc(src, out, san=False):
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(src):
        return
    flags = ["-g", "-O1", "-fsanitize=address,undefined", "-fno-sanitize-recover=all"] if san else ["-O2"]
    subprocess.run(["g++", "-std=c++17", *flags, "-o", out, src], check=True, capture_output=True)

def run(b, inp, t):
    s = time.time()
    r = subprocess.run([b], input=inp, capture_output=True, text=True, timeout=t)
    if r.returncode or r.stderr:
        raise RuntimeError(f"{b}: 종료 {r.returncode} {r.stderr[:400]}\n입력: {inp[:300]!r}")
    return norm(r.stdout), time.time() - s

def yesno(outs):
    words = {l for o in outs for l in o.split("\n")}
    return words <= {"YES", "NO"} or words <= {"Y", "N"}

def solve(job):
    n, k, san = job
    d = prob_dir(n)
    make = importlib.import_module(f"gen{n}").make
    sol = f"{TMP}/s{n}_{k}"
    cc(f"{d}/p{k}_sol.cpp", sol)
    old = [x if x.endswith("\n") else x + "\n" for x in open(f"{d}/p{k}_tests.txt", encoding="utf-8").read().split("=====\n")]
    cases, seen, dist = [], set(), collections.Counter()
    slow = [0.0]
    def add(inp, out):
        cases.append([inp, out]); seen.add(norm(inp)); dist[out] += 1
    for x in old:
        o, dt = run(sol, x, 5); slow[0] = max(slow[0], dt); add(x, o)
    extra = TOTAL - len(cases)
    want = {"s": round(extra * .40), "m": round(extra * .35)}
    want["l"] = extra - want["s"] - want["m"]
    rng = random.Random(20261222 * 1000 + n * 100 + k)
    isyn = yesno([c[1] for c in cases])
    cap = 36 if isyn else 27
    short = []
    for size in ("s", "m", "l"):
        got = tries = 0
        while got < want[size] and tries < 1500:
            tries += 1
            x = make(k, size, rng)
            if norm(x) in seen or len(x) > 2500:
                continue
            o, dt = run(sol, x, 5)
            if dist[o] >= cap and tries < 1200:  # 한 답으로 쏠리지 않게
                continue
            slow[0] = max(slow[0], dt); add(x, o); got += 1
        if got < want[size]:
            short.append((size, want[size] - got))
    # 모자라면 다른 크기로 채운다
    tries = 0
    while len(cases) < TOTAL and tries < 4000:
        tries += 1
        x = make(k, rng.choice("sml"), rng)
        if norm(x) in seen or len(x) > 2500:
            continue
        o, dt = run(sol, x, 5); slow[0] = max(slow[0], dt); add(x, o)
    base_count = len(cases)
    # 시간 초과를 거르는 큰 입력은 맨 뒤에 붙인다 (씨앗 고정)
    big_t = []
    for i, f in enumerate(BIG.get((n, k), [])):
        x = f(random.Random(20261223 * 1000 + n * 1000 + k * 10 + i))
        verify(n, k, x)
        assert len(x.encode()) <= 280000, ("입력 크기", n, k, len(x.encode()))
        o, dt = run(sol, x, 5)
        assert len(o.encode()) <= 8000, ("정답 크기", n, k, len(o.encode()))
        big_t.append((len(x.encode()), len(o.encode()), dt))
        add(x, o)
    info = dict(n=n, k=k, count=base_count, big=big_t, old=len(old), short=short, slow=max([slow[0]] + [t[2] for t in big_t]),
                top=dist.most_common(1)[0][1] / len(cases), topv=dist.most_common(1)[0][0][:30], yn=isyn,
                maxlen=max(len(c[0]) for c in cases), alt=None, err=[])
    alt = f"{ROOT}/alt/set{n}/p{k}.cpp"
    if os.path.exists(alt):
        a = f"{TMP}/a{n}_{k}"
        cc(alt, a)
        bad = []
        for i, (x, o) in enumerate(cases):
            try:
                got, _ = run(a, x, 10)
                if got != o: bad.append(i)
            except Exception as e:
                bad.append(i)
        info["alt"] = bad
    if san:
        b = f"{TMP}/d{n}_{k}"
        cc(f"{d}/p{k}_sol.cpp", b, True)
        for i, (x, o) in enumerate(cases):
            try:
                got, _ = run(b, x, 30)
                if got != o: info["err"].append((i, "출력 다름"))
            except Exception as e:
                info["err"].append((i, str(e)[:600])); break
    od = f"{ROOT}/problems/set{n}/more"
    os.makedirs(od, exist_ok=True)
    json.dump(cases, open(f"{od}/p{k}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    return info

def main():
    os.makedirs(TMP, exist_ok=True)
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    sets = [int(a) for a in args] or list(range(101, 113)) + [12]
    jobs = [(n, k, "--nosan" not in sys.argv) for n in sets for k in range(1, 9 if n == 12 else 11)]
    res = []
    with cf.ProcessPoolExecutor(2) as ex:
        futs = {ex.submit(solve, j): j for j in jobs}
        for f in cf.as_completed(futs):
            try:
                r = f.result()
            except Exception as e:
                print("실패", futs[f][:2], repr(e)[:900], flush=True); continue
            res.append(r)
            flag = []
            if r["count"] < TOTAL: flag.append(f"개수 {r['count']}")
            if r["slow"] > .5: flag.append(f"느림 {r['slow']:.2f}")
            if r["top"] > (.8 if r["yn"] else .6): flag.append(f"쏠림 {r['top']:.2f} {r['topv']!r}")
            if r["alt"]: flag.append(f"alt 불일치 {len(r['alt'])} {r['alt'][:5]}")
            if r["err"]: flag.append(f"ASan {r['err'][:1]}")
            if r["short"]: flag.append(f"크기 부족 {r['short']}")
            if flag: print(f"set{r['n']} p{r['k']}:", "; ".join(flag), flush=True)
    res.sort(key=lambda r: (r["n"], r["k"]))
    json.dump(res, open("/tmp/tg/report_" + "_".join(map(str, sets[:3])) + f"_{len(sets)}.json", "w"), ensure_ascii=False)
    print("문제", len(res), "입력", sum(r["count"] for r in res), "alt 있는 문제", sum(r["alt"] is not None for r in res),
          "최장 시간 %.3f" % max(r["slow"] for r in res), "큰 입력", sum(len(r["big"]) for r in res))

if __name__ == "__main__":
    main()
