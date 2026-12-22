from common import *

def grid01(rng, n, m, p, one="1", zero="0"):
    return [[one if rng.random() < p else zero for _ in range(m)] for _ in range(n)]

def snake(n, m, wall, path):
    g = [[path] * m for _ in range(n)]
    for i in range(1, n, 2):
        for j in range(m): g[i][j] = wall
        g[i][m - 1 if i % 4 == 1 else 0] = path
    return g

def make(k, size, rng):
    if k == 1:
        n = inr(pick(size, rng, (1, 6), (7, 30), (60, 100)), 1, 100)
        m = pick(size, rng, (0, 8), (5, 50), (100, 350))
        e = sample_edges(rng, n, min(m, 350))
        if rng.random() < .25 and n > 1:
            e = [(c, p) for c, p in tree_parents(rng, n).items()]
            rng.shuffle(e)
        inr(len(e), 0, 1000)
        return ln(n, len(e)) + rows(e)
    if k == 2:
        n, m = [inr(pick(size, rng, (1, 4), (5, 14), (20, 30)), 1, 30) for _ in range(2)]
        colors = rng.sample(range(1, 10), rng.choice([1, 2, 2, 3, 5]))
        g = [[rng.choice(colors) for _ in range(m)] for _ in range(n)]
        if rng.random() < .1:
            g = snake(n, m, 2, 1)
        r, c = rng.randrange(n), rng.randrange(m)
        new = rng.choice([x for x in range(1, 10) if x != g[r][c]])
        assert new != g[r][c]; inr(g, 1, 9)
        return ln(n, m) + rows(g) + ln(r + 1, c + 1, new)
    if k == 3:
        n = inr(pick(size, rng, (1, 6), (7, 30), (50, 100)), 1, 100)
        m = pick(size, rng, (0, 8), (5, 50), (80, 250))
        e = sample_edges(rng, n, m, directed=True)
        K = inr(pick(size, rng, (1, 6), (5, 30), (50, 100)), 1, 100)
        S = rng.choice([a for a, b in e]) if e and rng.random() < .8 else rng.randint(1, n)
        t = [rng.randint(1, n) for _ in range(K)]
        inr(len(e), 0, 1000)
        return ln(n, len(e)) + rows(e) + ln(S, K) + ln(t)
    if k == 4:
        n, m = [inr(pick(size, rng, (1, 4), (5, 14), (25, 34)), 1, 50) for _ in range(2)]
        p = rng.choice([0, .2, .4, .5, .6, .9, 1])
        g = grid01(rng, n, m, p, 1, 0)
        if rng.random() < .1: g = [[(i + j) % 2 for j in range(m)] for i in range(n)]
        return ln(n, m) + rows(g)
    if k == 5:
        n, m = [inr(pick(size, rng, (1, 4), (5, 14), (30, 48)), 1, 50) for _ in range(2)]
        p = rng.choice([0, .15, .3, .5, .6, .8, 1])
        g = grid01(rng, n, m, p, "#", ".")
        if rng.random() < .1: g = [["#" if (i + j) % 2 == 0 else "." for j in range(m)] for i in range(n)]
        return ln(n, m) + strs(g)
    if k == 6:
        while True:
            n, m = [pick(size, rng, (1, 3), (3, 4), (4, 5)) for _ in range(2)]
            if n * m >= 2: break
        p, q = rng.choice([0, 0, .15, .3, .5]), rng.choice([0, 0, .1, .2, .4])
        g = [[1 if rng.random() < p else 2 if rng.random() < q else 0 for _ in range(m)] for _ in range(n)]
        g[0][0] = g[n - 1][m - 1] = 0
        inr(n, 1, 5); inr(m, 1, 5)
        return ln(n, m) + rows(g)
    if k == 7:
        n = inr(pick(size, rng, (1, 7), (8, 30), (60, 100)), 1, 100)
        # 여러 덩어리로 나눈 뒤 덩어리마다 트리 + (가끔) 고리
        ids = list(range(1, n + 1)); rng.shuffle(ids)
        e, i = set(), 0
        while i < n:
            s = min(n - i, rng.randint(1, rng.choice([3, 4, 8, max(1, n)])))
            comp = ids[i:i + s]; i += s
            for j in range(1, s):
                e.add(frozenset((comp[j], comp[rng.randrange(j)])))
            if s >= 3 and rng.random() < .5:
                for _ in range(rng.randint(1, 3)):
                    e.add(frozenset(rng.sample(comp, 2)))
        if size == "l" and rng.random() < .5:
            comp = ids[:rng.randint(n // 3, n)]
            want = min(200, len(e) + 120)
            for _ in range(600):
                if len(e) >= want or len(comp) < 3: break
                e.add(frozenset(rng.sample(comp, 2)))
        e = [tuple(x) for x in e][:200]
        rng.shuffle(e)
        e = [(a, b) if rng.random() < .5 else (b, a) for a, b in e]
        assert all(a != b for a, b in e); inr(len(e), 0, 200)
        return ln(n, len(e)) + rows(e)
    if k == 8:
        n, m = [inr(pick(size, rng, (1, 5), (5, 14), (30, 48)), 1, 50) for _ in range(2)]
        p = rng.choice([.2, .4, .5, .6, .8])
        g = grid01(rng, n, m, p, "#", ".")
        if rng.random() < .5 and n > 2 and m > 2:
            for i in range(n): g[i][0] = g[i][m - 1] = "#"
            for j in range(m): g[0][j] = g[n - 1][j] = "#"
            for _ in range(rng.choice([0, 0, 1, 3])):
                i, j = rng.choice([(0, rng.randrange(m)), (n - 1, rng.randrange(m)), (rng.randrange(n), 0)])
                g[i][j] = "."
        return ln(n, m) + strs(g)
    if k == 9:
        n, m = [inr(pick(size, rng, (1, 4), (5, 12), (20, 30)), 1, 50) for _ in range(2)]
        D = rng.choice([1, 2, 3, rng.randint(1, 20), 10000])
        mode = rng.choice(["rand", "rand", "grad", "grad", "flat"])
        if mode == "flat":
            g = [[7] * m for _ in range(n)]
        elif mode == "grad":
            step = rng.choice([1, 1, D if D < 100 else 3])
            g = [[1 + (i + j) * step + (rng.randint(0, 1) if rng.random() < .15 else 0) for j in range(m)] for i in range(n)]
        else:
            hi = rng.choice([4, 10, 30, 10000 if n * m < 400 else 99])
            g = mat(rng, n, m, 1, hi)
        inr(g, 1, 10000); inr(D, 1, 10000)
        return ln(n, m, D) + rows(g)
    if k == 10:
        n = inr(pick(size, rng, (1, 4), (5, 14), (25, 30)), 1, 30)
        mode = rng.choice(["rand"] * 8 + ["nowater", "noland"])
        a, b = rng.choice([.25, .45, .6]), rng.choice([0, .05, .2])
        g = [[2 if rng.random() < b else 1 if rng.random() < a else 0 for _ in range(n)] for _ in range(n)]
        if mode == "nowater": g = [[x or rng.choice([1, 2]) for x in r] for r in g]
        if mode == "noland": g = [[0 if x == 1 else x for x in r] for r in g]
        return ln(n) + rows(g)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(105, make)
