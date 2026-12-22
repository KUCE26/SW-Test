import re
from gen157 import word, ints
from gen158 import nums, cnt

def lines(rng, n, f): return f"{n}\n" + "".join(f() + "\n" for _ in range(n))

def make(k, size, rng):
    if k == 1:
        n = cnt(size, rng, 100); v = rng.choice([1000, 3]); return f"{n}\n{nums(rng, n, -v, v)}\n"
    if k == 2:
        n = cnt(size, rng, 100); pool = [word(rng, 1, 8) for _ in range(rng.choice([1, 3, 8, 30]))]
        return lines(rng, n, lambda: rng.choice(pool))
    if k == 3:
        n = cnt(size, rng, 200)
        if size == "l": n = rng.randint(150, 200)
        lo, hi = rng.choice([(1, 1000000), (1, 10), (999000, 1000000)]); return f"{n}\n{nums(rng, n, lo, hi)}\n"
    if k == 4:
        n = cnt(size, rng, 200)
        ks = rng.choice([["L", "R", "PL", "PR"], ["L", "R", "R", "L", "PL"], ["R", "PL", "PR", "PR"]])
        def f():
            c = rng.choice(ks); return f"{c} {rng.randint(1, 100)}" if c in ("L", "R") else c
        return lines(rng, n, f)
    if k == 5:
        n = cnt(size, rng, 200); hi = rng.choice([3, 20, 100])
        def f():
            c = rng.choice(["add", "add", "add", "del", "has", "ends"]); return c if c == "ends" else f"{c} {rng.randint(1, hi)}"
        return lines(rng, n, f)
    if k == 6:
        n = cnt(size, rng, 150); pool = [word(rng, 1, 8) for _ in range(rng.choice([2, 5, 20]))]
        def f():
            c = rng.choice(["order"] * 4 + ["serve", "cancel"])
            if c == "order": return f"order {rng.choice(pool)} {rng.choice([1, 2, 100, rng.randint(1, 100)])}"
            return c if c == "serve" else f"cancel {rng.choice(pool)}"
        return lines(rng, n, f)

def check(k, x):
    L = x.split("\n"); assert L[-1] == ""; L = L[:-1]
    if k in (1, 3):
        n, = ints(L[0], (1, 100 if k == 1 else 200)); assert len(L) == 2
        ints(L[1], *[(-1000, 1000) if k == 1 else (1, 1000000)] * n); return
    n, = ints(L[0], (1, {2: 100, 4: 200, 5: 200, 6: 150}[k])); assert len(L) == n + 1
    for l in L[1:]:
        if k == 2: assert re.fullmatch(r"[a-z]{1,10}", l), l
        elif k == 4:
            if l not in ("PL", "PR"):
                c, v = l.split(); assert c in ("L", "R"); ints(v, (1, 100))
        elif k == 5:
            if l != "ends":
                c, v = l.split(); assert c in ("add", "del", "has"); ints(v, (1, 100))
        else:
            m = re.fullmatch(r"order [a-z]{1,8} (\d+)|cancel [a-z]{1,8}|serve", l); assert m, l
            if m[1]: assert 1 <= int(m[1]) <= 100

def ref(k, x):
    L = [l.split() for l in x.split("\n")[1:-1]]
    out = []
    if k == 4:
        d = []
        for p in L:
            if p[0] == "L": d = [p[1]] + d
            elif p[0] == "R": d = d + [p[1]]
            elif not d: out.append("-1")
            elif p[0] == "PL": out.append(d[0]); d = d[1:]
            else: out.append(d[-1]); d = d[:-1]
        return out + [" ".join(d) if d else "empty"]
    if k == 5:
        have = [False] * 101
        for p in L:
            on = [i for i in range(101) if have[i]]
            if p[0] == "ends": out.append(f"{on[0]} {on[-1]}" if on else "empty")
            elif p[0] == "has": out.append("yes" if have[int(p[1])] else "no")
            else: have[int(p[1])] = p[0] == "add"
        return out + [str(sum(have))]
    w = {}
    for p in L:
        if p[0] == "order": w[p[1]] = w.get(p[1], 0) + int(p[2])
        elif p[0] == "cancel": w.pop(p[1], None)
        elif w:
            key = min(w, key=lambda a: (-w[a], a)); out.append(f"{key} {w.pop(key)}")
        else: out.append("none")
    return out + [f"{a} {w[a]}" for a in sorted(w, key=lambda a: (-w[a], a))] + [str(len(w))]
