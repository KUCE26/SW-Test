import re, string
AZ = string.ascii_lowercase
def word(rng, a, b): return "".join(rng.choice(AZ) for _ in range(rng.randint(a, b)))
def num(rng, lo, hi): return rng.choice([lo, hi, rng.randint(lo, hi), rng.randint(lo, hi), rng.randint(lo, min(hi, lo + 5))])
def names(rng, n):
    s = {}
    while len(s) < n: s[word(rng, 1, 7)] = 1
    return list(s)

def make(k, size, rng):
    if k == 1: return f"{word(rng, 1, 10)} {num(rng, 0, 1000)} {num(rng, 0, 1000)}\n"
    if k == 2:
        a = [num(rng, 0, 100), num(rng, 0, 100)]; b = [num(rng, 0, 100), num(rng, 0, 100)]
        if rng.random() < .3: b[0] = a[0]
        return f"{a[0]} {a[1]}\n{b[0]} {b[1]}\n"
    if k == 3:
        a = [num(rng, 0, 100), num(rng, 0, 59)]; b = [num(rng, 0, 100), num(rng, 0, 59)]
        t = rng.random()
        if t < .12: b = a[:]
        elif t < .45: b[0] = a[0]
        return f"{a[0]} {a[1]}\n{b[0]} {b[1]}\n"
    if k == 4:
        n = rng.randint(*{"s": (1, 4), "m": (5, 40), "l": (180, 200)}[size]); v = rng.choice([2, 10, 1000])
        return f"{n}\n" + "".join(f"{rng.randint(-v, v)} {rng.randint(-v, v)}\n" for _ in range(n))
    if k == 5:
        n = rng.randint(*{"s": (1, 4), "m": (5, 30), "l": (90, 100)}[size]); lo, hi = rng.choice([(0, 100), (0, 1), (49, 51), (99, 100)])
        return f"{n}\n" + "".join(f"{x} {rng.randint(lo, hi)} {rng.randint(lo, hi)}\n" for x in names(rng, n))
    if k == 6:
        n, m = [rng.randint(*{"s": (1, 3), "m": (4, 10), "l": (25, 30)}[size]) for _ in range(2)]
        al = rng.choice(["0000012", "000123456789", "00000000009", "0000000000000005555"])
        q = rng.choice([1, 100, rng.randint(1, 100), rng.randint(2, 8)])
        return f"{n} {m} {q}\n{rng.randrange(n)} {rng.randrange(m)}\n" + "".join("".join(rng.choice(al) for _ in range(m)) + "\n" for _ in range(n))

def ints(line, *rng_):
    v = list(map(int, line.split())); assert len(v) == len(rng_) and line == " ".join(map(str, v)), line
    assert all(a <= x <= b for x, (a, b) in zip(v, rng_)), line
    return v

def check(k, x):
    L = x.split("\n"); assert L[-1] == ""; L = L[:-1]
    if k == 1:
        assert len(L) == 1; a = L[0].split(); assert re.fullmatch(r"[a-z]{1,10}", a[0]); ints(" ".join(a[1:]), (0, 1000), (0, 1000))
    elif k in (2, 3):
        assert len(L) == 2
        for l in L: ints(l, (0, 100), (0, 100 if k == 2 else 59))
    elif k == 4:
        n, = ints(L[0], (1, 200)); assert len(L) == n + 1
        for l in L[1:]: ints(l, (-1000, 1000), (-1000, 1000))
    elif k == 5:
        n, = ints(L[0], (1, 100)); assert len(L) == n + 1
        ns = []
        for l in L[1:]:
            a = l.split(); assert re.fullmatch(r"[a-z]{1,10}", a[0]); ns.append(a[0]); ints(" ".join(a[1:]), (0, 100), (0, 100))
        assert len(set(ns)) == n
    else:
        n, m, q = ints(L[0], (1, 30), (1, 30), (1, 100)); ints(L[1], (0, n - 1), (0, m - 1)); assert len(L) == n + 2
        assert all(re.fullmatch(r"[0-9]{%d}" % m, r) for r in L[2:])

def ref(k, x):
    L = x.split("\n")[:-1]
    if k == 4:
        p = [tuple(map(int, l.split())) for l in L[1:]]
        r, c = sorted(p, key=lambda q: (-(abs(q[0]) + abs(q[1])), q))[0]; return [f"{r} {c} {abs(r) + abs(c)}"]
    if k == 5:
        s = [(a, int(b) + int(c)) for a, b, c in (l.split() for l in L[1:])]; total = sum(t for _, t in s)
        pick = [f"{a} {t}" for a, t in s if t * len(s) >= total]; return pick + [str(len(pick))]
    n, m, q = map(int, L[0].split()); sr, sc = map(int, L[1].split())
    box = {(r, c): int(L[2 + r][c]) for r in range(n) for c in range(m) if L[2 + r][c] != "0"}
    out, tot = [], 0
    while box and len(out) < q:
        p = min(box, key=lambda p: (-box[p], abs(p[0] - sr) + abs(p[1] - sc), p))
        tot += abs(p[0] - sr) + abs(p[1] - sc); sr, sc = p; del box[p]; out.append(f"{p[0]} {p[1]}")
    return out + [str(tot)]
