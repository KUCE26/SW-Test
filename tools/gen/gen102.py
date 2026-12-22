from common import *

def make(k, size, rng):
    if k == 1:
        n = inr(pick(size, rng, (2, 6), (7, 30), (70, 100)), 2, 100)
        v = rng.choice([1, 3, 10, 100])
        a = ints(rng, n, -v, v)
        i, j = rng.sample(range(n), 2)
        s = a[i] + a[j] if rng.random() < .75 else rng.choice([-200, 200, 0, rng.randint(-200, 200)])
        inr(a, -100, 100); inr(s, -200, 200)
        return ln(n, s) + ln(a)
    if k == 2:
        n = inr(pick(size, rng, (1, 4), (5, 10), (13, 15)), 1, 15)
        a = ints(rng, n, 1, rng.choice([10, 100, 100]))
        t = sum(a)
        w = rng.choice([1, 1000, t, max(1, t // 2), rng.randint(1, max(1, t)), rng.randint(1, 1000)])
        w = max(1, min(1000, w)); inr(a, 1, 100)
        return ln(n, w) + ln(a)
    if k == 3:
        n = inr(pick(size, rng, (3, 5), (6, 20), (40, 50)), 3, 50)
        a = ints(rng, n, 1, rng.choice([10, 100, 1000]))
        t = rng.choice([0, 3000, sum(rng.sample(a, 3)), rng.randint(0, 3000), sum(rng.sample(a, 3)) + rng.choice([-1, 1])])
        t = max(0, min(3000, t)); inr(a, 1, 1000)
        return ln(n, t) + ln(a)
    if k == 4:
        n = inr(pick(size, rng, (1, 4), (5, 10), (13, 15)), 1, 15)
        v = rng.choice([5, 20, 100])
        g = mat(rng, n, 2, 1, v)
        tw, ts = sum(r[0] for r in g), sum(r[1] for r in g)
        w = rng.choice([tw, 1500, rng.randint(tw // 3, tw), 0])
        s = rng.choice([0, rng.randint(0, ts * 2 // 3), rng.randint(0, ts // 2), ts])
        inr(w, 0, 1500); inr(s, 0, 1500); inr(g, 1, 100)
        return ln(n, w, s) + rows(g)
    if k == 5:
        n = inr(pick(size, rng, (1, 3), (4, 6), (7, 8)), 1, 8)
        v = rng.choice([1, 3, 10, 100])
        f = ints(rng, n, 0, v)
        g = mat(rng, n, n, 0, v)
        for i in range(n): g[i][i] = 0
        inr(f, 0, 100); inr(g, 0, 100)
        return ln(n) + ln(f) + rows(g)
    if k == 6:
        n = pick(size, rng, (1, 2), (3, 5), (6, 8)) * 2
        inr(n, 2, 16)
        a = ints(rng, n, 1, rng.choice([5, 100, 1000]))
        side = set(rng.sample(range(1, n + 1), n // 2))
        cross = [(x, y) for x, y in pairs(n) if (x in side) != (y in side)]
        mode = rng.choice(["good", "good", "none", "bad"])
        m = 0 if mode == "none" else rng.randint(1, min(40, len(cross), max(1, n)))
        p = rng.sample(cross, m)
        if mode == "bad" and n >= 4:
            x, y, z = rng.sample(range(1, n + 1), 3)
            extra = [(x, y), (y, z), (x, z)]
            have = {frozenset(e) for e in extra}
            p = [e for e in p if frozenset(e) not in have][:37] + extra
            rng.shuffle(p)
        assert len(p) <= 40 and all(x != y for x, y in p); inr(a, 1, 1000)
        return ln(n, len(p)) + ln(a) + rows(p)
    if k == 7:
        length = pick(size, rng, (1, 2), (3, 4), (5, 6))
        x = str(rng.randint(10 ** (length - 1), 10 ** length - 1))
        q = {"s": .5, "m": .6, "l": .6}[size]
        p = "".join("?" if rng.random() < q else c for c in x)
        kk = rng.choice([1, 2, 3, 7, 11, rng.randint(1, 50), rng.randint(1, 1000), 1000])
        for d in range(2, 30):
            if rng.random() < .3 and int(x) % d == 0: kk = d
        assert 1 <= len(p) <= 6 and p[0] != "0" and 1 <= kk <= 1000
        return ln(p, kk)
    if k == 8:
        n, m = [inr(pick(size, rng, (1, 3), (4, 8), (12, 15)), 1, 15) for _ in range(2)]
        p = rng.choice([0, .1, .3, .6, 1])
        g = chars(rng, n, m, {"#": p, ".": 1 - p})
        stones = sum(r.count("#") for r in g)
        kk = inr(rng.choice([0, 0, 1, 2, rng.randint(0, 10), stones, 225]), 0, 225)
        return ln(n, m, kk) + strs(g)
    if k == 9:
        n, m = [pick(size, rng, (1, 4), (4, 7), (8, 10)) for _ in range(2)]
        kk = rng.randint(1, min(4, n * m))
        cnt = rng.randint(kk, min(12, n * m))
        p = rng.choice([0, .15, .25, .4])
        g = chars(rng, n, m, {"#": p, ".": 1 - p})
        for c in rng.sample(range(n * m), cnt):
            g[c // m][c % m] = "o"
        L = rng.choice([1, 2, 10, rng.randint(1, 10)])
        inr(n, 1, 10); inr(m, 1, 10); inr(kk, 1, 4); inr(L, 1, 10)
        assert kk <= sum(r.count("o") for r in g) <= 12
        return ln(n, m, kk, L) + strs(g)
    if k == 10:
        n = inr(pick(size, rng, (1, 3), (3, 6), (8, 10)), 1, 10)
        m = inr(pick(size, rng, (1, 3), (4, 10), (16, 20)), 1, 20)
        a, b = [rng.choice([0, 1, rng.randint(0, 10), rng.randint(0, 40), 100]) for _ in range(2)]
        inr(a, 0, 100); inr(b, 0, 100)
        return ln(n, m, a, b) + rows(mat(rng, n, m, -9, rng.choice([9, 9, 3, -1])))

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(102, make)
