from common import *

def cg(rng, n, m, p):
    return [["#" if rng.random() < p else "." for _ in range(m)] for _ in range(n)]

def dims(size, rng, s=(1, 4), m=(5, 12), l=(20, 30)):
    while True:
        a, b = pick(size, rng, s, m, l), pick(size, rng, s, m, l)
        if a * b >= 3: return a, b

def place(rng, g, marks):
    n, m = len(g), len(g[0])
    cells = rng.sample(range(n * m), len(marks))
    for c, ch in zip(cells, marks):
        g[c // m][c % m] = ch

P = [0, .1, .2, .3, .4]

def make(k, size, rng):
    if k == 1:
        n, m = [inr(pick(size, rng, (1, 4), (5, 14), (25, 30)), 1, 30) for _ in range(2)]
        p = rng.choice(P)
        g = [[1 if rng.random() < p else 0 for _ in range(m)] for _ in range(n)]
        r, c = rng.choice([(n - 1, m - 1), (rng.randrange(n), rng.randrange(m)), (rng.randrange(n), m - 1)])
        g[0][0] = g[r][c] = 0
        return ln(n, m) + rows(g) + ln(r + 1, c + 1)
    if k == 2:
        n = inr(pick(size, rng, (1, 6), (7, 30), (60, 100)), 1, 100)
        m = pick(size, rng, (0, 7), (5, 40), (60, 250))
        e = sample_edges(rng, n, m)
        inr(len(e), 0, 500)
        S = e[0][0] if e and rng.random() < .7 else rng.randint(1, n)
        return ln(n, len(e), S) + rows(e)
    if k == 3:
        n = inr(pick(size, rng, (1, 6), (7, 30), (60, 100)), 1, 100)
        m = pick(size, rng, (0, 7), (5, 40), (60, 250))
        e = sample_edges(rng, n, m)
        if rng.random() < .3 and n > 1:
            e = list(tree_parents(rng, n).items())
            if rng.random() < .5: e = e[:rng.randint(0, len(e))]
        return ln(n, len(e)) + rows(e)
    if k == 4:
        n = inr(pick(size, rng, (2, 6), (7, 14), (22, 30)), 2, 30)
        g = cg(rng, n, n, rng.choice([0, .1, .25, .4]))
        a = (rng.randrange(n), rng.randrange(n))
        b = a if rng.random() < .07 else (rng.randrange(n), rng.randrange(n))
        g[a[0]][a[1]] = g[b[0]][b[1]] = "."
        return ln(n) + strs(g) + ln(a[0] + 1, a[1] + 1) + ln(b[0] + 1, b[1] + 1)
    if k == 5:
        L = inr(pick(size, rng, (1, 8), (9, 200), (1000, 100000)), 1, 100000)
        if rng.random() < .1: L = 100000
        S = rng.choice([0, L, rng.randint(0, L), rng.randint(0, min(L, 10))])
        T = rng.choice([0, L, rng.randint(0, L), rng.randint(0, L), S])
        inr(S, 0, L); inr(T, 0, L)
        return ln(S, T, L)
    if k == 6:
        n, m = [inr(pick(size, rng, (1, 4), (5, 14), (30, 48)), 1, 50) for _ in range(2)]
        g = cg(rng, n, m, rng.choice(P))
        na = rng.choice([0, 1, 1, 2, 4]); nb = rng.choice([0, 1, 1, 2, 4])
        cells = rng.sample(range(n * m), min(n * m, na + nb))
        for i, c in enumerate(cells):
            g[c // m][c % m] = "A" if i < na else "B"
        return ln(n, m) + strs(g)
    if k in (7, 8, 9):
        n, m = dims(size, rng)
        g = cg(rng, n, m, rng.choice(P))
        inr(n, 1, 30); inr(m, 1, 30)
        if k == 7:
            place(rng, g, "SE")
            return ln(n, m) + strs(g)
        if k == 8:
            pairs_ = rng.randint(0, min(rng.choice([1, 3, 9]), (n * m - 2) // 2))
            digits = rng.sample("123456789", pairs_)
            place(rng, g, "SE" + "".join(d + d for d in digits))
            flat = "".join("".join(r) for r in g)
            assert all(flat.count(d) in (0, 2) for d in "123456789")
            return ln(n, m) + strs(g)
        if size != "s" and rng.random() < .4:
            g = cg(rng, n, m, rng.choice([.3, .45]))
        K = inr(rng.choice([0, 1, 2, 3, 5]), 0, 5)
        nc = min(n * m - 2, rng.choice([0, 1, 3, n * m // 10]))
        place(rng, g, "SE" + "C" * nc)
        return ln(n, m, K) + strs(g)
    if k == 10:
        n, m = dims(size, rng)
        T = inr(rng.randint(1, 5), 1, 5)
        g = cg(rng, n, m, rng.choice(P))
        ne = rng.randint(1, min(3, n * m - 2))
        nw = min(n * m - 2 - ne, rng.choice([0, 1, 1, 2, 3 if size != "l" else 6]))
        place(rng, g, "SP" + "E" * ne + "*" * nw)
        flat = "".join("".join(r) for r in g)
        assert flat.count("S") == 1 and flat.count("P") == 1 and flat.count("E") >= 1
        return ln(n, m, T) + strs(g)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(106, make)
