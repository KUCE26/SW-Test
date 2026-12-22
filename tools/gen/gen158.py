import itertools, re, string
from gen157 import word, num, names, ints
def nums(rng, n, lo, hi): return " ".join(str(rng.randint(lo, hi)) for _ in range(n))
def cnt(size, rng, hi): return rng.randint(*{"s": (1, 5), "m": (6, hi // 3), "l": (hi * 9 // 10, hi)}[size])

def make(k, size, rng):
    if k in (1, 2):
        n = cnt(size, rng, 100); lo = 1 if k == 1 else 0
        hi = rng.choice([1000, 3, 12])
        return f"{n}\n{nums(rng, n, lo, hi)}\n"
    if k == 3:
        n = cnt(size, rng, 100); lo, hi = rng.choice([(1, 300), (100, 102), (299, 300)])
        return f"{n}\n" + "".join(f"{x} {rng.randint(lo, hi)}\n" for x in names(rng, n))
    if k == 4:
        n = cnt(size, rng, 200); v = rng.choice([1000, 3, 25])
        return f"{n}\n{nums(rng, n, -v, v)}\n"
    if k == 5:
        n = cnt(size, rng, 100); a, b = rng.choice([(1000, 1000), (2, 2), (1, 50)])
        return f"{n}\n" + "".join(f"{x} {rng.randint(0, a)} {rng.randint(0, b)}\n" for x in names(rng, n))
    if k == 6:
        n = rng.randint(*{"s": (1, 3), "m": (4, 6), "l": (7, 8)}[size]); lo, hi = rng.choice([(-100, 100), (0, 2), (-3, 3), (-100, -90)])
        a = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i): a[i][j] = a[j][i] = rng.randint(lo, hi)
        return f"{n}\n{' '.join(names(rng, n))}\n" + "".join(" ".join(map(str, r)) + "\n" for r in a)

def check(k, x):
    L = x.split("\n"); assert L[-1] == ""; L = L[:-1]
    if k in (1, 2, 4):
        n, = ints(L[0], (1, 200 if k == 4 else 100)); assert len(L) == 2
        r = {1: (1, 1000), 2: (0, 1000), 4: (-1000, 1000)}[k]; ints(L[1], *[r] * n)
    elif k in (3, 5):
        n, = ints(L[0], (1, 100)); assert len(L) == n + 1
        ns = []
        for l in L[1:]:
            a = l.split(); assert re.fullmatch(r"[a-z]{1,10}", a[0]); ns.append(a[0])
            ints(" ".join(a[1:]), *([(1, 300)] if k == 3 else [(0, 1000)] * 2))
        assert len(set(ns)) == n
    else:
        n, = ints(L[0], (1, 8)); assert len(L) == n + 2
        ns = L[1].split(); assert len(set(ns)) == n and all(re.fullmatch(r"[a-z]{1,10}", s) for s in ns)
        a = [ints(l, *[(-100, 100)] * n) for l in L[2:]]
        assert all(a[i][i] == 0 and a[i][j] == a[j][i] for i in range(n) for j in range(n))

def ref(k, x):
    L = x.split("\n")[:-1]
    if k == 4:
        s = sorted(set(map(int, L[1].split()))); return [str(len(s)), " ".join(map(str, s))]
    if k == 5:
        p = sorted((l.split() for l in L[1:]), key=lambda a: (-int(a[1]), int(a[2]), a[0]))
        return [f"{i + 1} {a[0]}" for i, a in enumerate(p)]
    n = int(L[0]); nm = L[1].split(); a = [list(map(int, l.split())) for l in L[2:]]
    s, order = min((-sum(a[p[i]][p[i + 1]] for i in range(n - 1)), [nm[i] for i in p]) for p in itertools.permutations(range(n)))
    return [str(-s), " ".join(order)]
