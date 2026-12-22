import itertools
from gen157 import num, ints
from gen158 import nums, cnt

def make(k, size, rng):
    if k == 1: return f"{num(rng, -1000, 1000)} {num(rng, -1000, 1000)}\n"
    if k == 2: return f"{num(rng, 0, 1000000)} {num(rng, 0, 1000000)}\n"
    if k == 3:
        n = cnt(size, rng, 100); hi = rng.choice([29, 3, 29, 10]); lo = rng.choice([0, 0, max(0, hi - 2)])
        return f"{n}\n{nums(rng, n, lo, hi)}\n"
    if k == 4:
        n = rng.choice([1, 30, rng.randint(2, 10), rng.randint(2, 30)]); q = cnt(size, rng, 200)
        def f():
            c = rng.choice(["on", "on", "off", "flip", "ask", "count"]); return c if c == "count" else f"{c} {rng.choice([0, n - 1, rng.randrange(n)])}"
        return f"{n} {q}\n" + "".join(f() + "\n" for _ in range(q))
    if k == 5:
        n = cnt(size, rng, 150); v = rng.choice([100, 5])
        if rng.random() < .5:
            p = list(range(1, n + 1)); rng.shuffle(p); nx = {p[i]: p[i + 1] for i in range(n - 1)}
            nx[p[-1]] = rng.choice([0, 0, p[0], p[-1]]); s = p[0]
        else:
            nx = {i: rng.randint(0, n) for i in range(1, n + 1)}; s = rng.randint(1, n)
        return f"{n} {s}\n" + "".join(f"{rng.randint(-v, v)} {nx[i]}\n" for i in range(1, n + 1))
    if k == 6:
        n = rng.randint(*{"s": (1, 4), "m": (5, 10), "l": (13, 15)}[size])
        q = rng.randint(0, min(30, n * (n - 1) // 2)); w, v = rng.choice([(100, 100), (5, 5), (20, 30)])
        L = rng.choice([1, 1000, rng.randint(1, n * w // 2 + 1), rng.randint(1, n * w)]); L = min(max(L, 1), 1000)
        pairs = rng.sample(list(itertools.combinations(range(1, n + 1), 2)), q)
        return f"{n} {q} {L}\n" + "".join(f"{rng.randint(1, w)} {rng.randint(1, v)}\n" for _ in range(n)) + "".join(f"{a} {b}\n" for a, b in pairs)

def check(k, x):
    L = x.split("\n"); assert L[-1] == ""; L = L[:-1]
    if k in (1, 2):
        assert len(L) == 1; ints(L[0], *[(-1000, 1000) if k == 1 else (0, 1000000)] * 2)
    elif k == 3:
        n, = ints(L[0], (1, 100)); assert len(L) == 2; ints(L[1], *[(0, 29)] * n)
    elif k == 4:
        n, q = ints(L[0], (1, 30), (1, 200)); assert len(L) == q + 1
        for l in L[1:]:
            if l != "count":
                c, v = l.split(); assert c in ("on", "off", "flip", "ask"); ints(v, (0, n - 1))
    elif k == 5:
        a, b = map(int, L[0].split()); n, s = ints(L[0], (1, 150), (1, a)); assert len(L) == n + 1
        for l in L[1:]: ints(l, (-100, 100), (0, n))
    else:
        n, q, _ = ints(L[0], (1, 15), (0, 30), (1, 1000)); assert len(L) == 1 + n + q
        for l in L[1:n + 1]: ints(l, (1, 100), (1, 100))
        for l in L[n + 1:]:
            a, b = ints(l, (1, n), (1, n)); assert a != b

def ref(k, x):
    L = x.split("\n")[:-1]
    if k == 4:
        n = int(L[0].split()[0]); st = [0] * n; out = []
        for l in L[1:]:
            p = l.split()
            if p[0] == "count": out.append(str(sum(st))); continue
            i = int(p[1])
            if p[0] == "ask": out.append(str(st[i]))
            else: st[i] = {"on": 1, "off": 0, "flip": 1 - st[i]}[p[0]]
        return out + ["".join(map(str, st))]
    d = list(map(int, x.split()))
    if k == 5:
        c, seen = d[1], []
        while c and c not in seen: seen.append(c); c = d[2 * c + 1]
        return [f"{len(seen)} {sum(d[2 * i] for i in seen)}", "END" if c == 0 else "LOOP"]
    n, q, lim = d[:3]; it = [(d[3 + 2 * i], d[4 + 2 * i]) for i in range(n)]
    bad = [(d[3 + 2 * n + 2 * i] - 1, d[4 + 2 * n + 2 * i] - 1) for i in range(q)]
    best = None
    def go(i, chosen, w, v):
        nonlocal best
        if w > lim: return
        if i == n:
            key = (-v, w, sorted(chosen, reverse=True))
            if best is None or key < best: best = key
            return
        go(i + 1, chosen, w, v)
        if not any((a == i and b in chosen) or (b == i and a in chosen) for a, b in bad):
            go(i + 1, chosen | {i}, w + it[i][0], v + it[i][1])
    go(0, frozenset(), 0, 0)
    v, w, c = best
    return [f"{-v} {w}", " ".join(str(i + 1) for i in sorted(c)) if c else "none"]
