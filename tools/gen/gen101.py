from common import *

def make(k, size, rng):
    if k == 1:
        n, m = [inr(pick(size, rng, (1, 4), (5, 12), (14, 20)), 1, 20) for _ in range(2)]
        return ln(n, m) + rows(mat(rng, n, m, -100, 100)) if n * m < 380 else ln(n, m) + rows(mat(rng, n, m, -99, 99))
    if k == 2:
        n, m = [pick(size, rng, (1, 3), (4, 12), (15, 20)) for _ in range(2)]
        r, c = rng.choice([0, n - 1, rng.randrange(n)]), rng.choice([0, m - 1, rng.randrange(m)])
        inr(r, 0, n - 1); inr(c, 0, m - 1)
        return ln(n, m) + rows(mat(rng, n, m, 0, 100)) + ln(r, c)
    if k == 3:
        n, m = [pick(size, rng, (1, 4), (5, 12), (20, 28)) for _ in range(2)]
        v = rng.choice([1, 2, 9, 100 if n * m < 450 else 50])
        g = mat(rng, n, m, -v, rng.choice([v, v, 0]))
        if rng.random() < .4:  # 열이 이기는 판
            j = rng.randrange(m)
            for r in g: r[j] = v
        return ln(n, m) + rows(g)
    if k == 4:
        n = pick(size, rng, (1, 5), (6, 14), (20, 28))
        return ln(n) + rows(mat(rng, n, n, -100 if n < 22 else -9, 100 if n < 22 else 9))
    if k == 5:
        n = pick(size, rng, (1, 4), (5, 12), (22, 30))
        kk = inr(rng.choice([1, n, rng.randint(1, n), max(1, n // 2)]), 1, n)
        v = 100 if n < 22 else 9
        return ln(n, kk) + rows(mat(rng, n, n, -v, rng.choice([v, v, 0, -v + 1])))
    if k == 6:
        n, m = [pick(size, rng, (1, 5), (4, 12), (14, 20)) for _ in range(2)]
        if size == "s" and rng.random() < .3:
            n, m = rng.choice([(1, m), (n, 1)])
        kk = inr(rng.choice([1, 2, 3, n * m, 400, rng.randint(1, 400), rng.randint(1, 10)]), 1, 400)
        return ln(n, m, kk)
    if k == 7:
        n, m, q = {"s": lambda: (rng.randint(1, 4), rng.randint(1, 4), rng.randint(1, 5)),
                   "m": lambda: (rng.randint(5, 12), rng.randint(5, 12), rng.randint(5, 30)),
                   "l": lambda: rng.choice([(16, 20, 100), (10, 10, 180), (25, 25, 30), (1, 100, 120), (100, 1, 120), (20, 20, 80)])}[size]()
        v = 100 if n * m < 420 else 9
        s = ln(n, m, q) + rows(mat(rng, n, m, -v, v))
        for _ in range(q):
            r1, r2 = rng.randint(1, n), rng.randint(1, n)
            c1, c2 = rng.randint(1, m), rng.randint(1, m)
            if rng.random() < .15: r1, c1, r2, c2 = n, m, 1, 1
            inr([r1, r2], 1, n); inr([c1, c2], 1, m)
            s += ln(r1, c1, r2, c2)
        return s
    if k == 8:
        h, w = {"s": [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)], "m": [(2, 2), (2, 3), (3, 2), (3, 3), (2, 4), (4, 2)],
                "l": [(3, 3), (3, 4), (4, 3), (4, 4), (2, 4)]}[size][rng.randrange(5)]
        inr([h, w], 1, 4)
        n = h * w
        def shuffled(groups, each):
            order = list(range(groups)); rng.shuffle(order)
            res = []
            for g in order:
                inner = list(range(each)); rng.shuffle(inner)
                res += [g * each + i for i in inner]
            return res
        rs, cs = shuffled(w, h), shuffled(h, w)
        num = list(range(1, n + 1)); rng.shuffle(num)
        g = [[num[(w * (r % h) + r // h + c) % n] for c in cs] for r in rs]
        mode = rng.choice(["ok", "ok", "row", "col", "box", "box", "sum"])
        if mode == "row" and n > 1:
            r, c = rng.randrange(n), rng.randrange(n)
            g[r][c] = g[r][c] % n + 1
        elif mode == "col" and n > 1:
            r = rng.randrange(n); a, b = rng.sample(range(n), 2)
            g[r][a], g[r][b] = g[r][b], g[r][a]
        elif mode == "box" and n > 1:
            a, b = rng.sample(range(n), 2)
            if rng.random() < .5: g[a], g[b] = g[b], g[a]
            else:
                for r in g: r[a], r[b] = r[b], r[a]
        elif mode == "sum" and n >= 4:
            r = rng.randrange(n)
            a, b = rng.sample(range(n), 2)
            x, y = g[r][a], g[r][b]
            if abs(x - y) >= 2 and (x + y) % 2 == 0:
                g[r][a] = g[r][b] = (x + y) // 2
            else:
                g[r][a] = y
        inr(g, 1, n)
        return ln(h, w) + rows(g)
    if k == 9:
        n, m = [pick(size, rng, (1, 3), (2, 6), (7, 10)) for _ in range(2)]
        q = inr(pick(size, rng, (1, 4), (4, 12), (25, 30)), 1, 30)
        s = ln(n, m, q) + rows(mat(rng, n, m, 0, 99))
        for _ in range(q):
            t = rng.choice("HVTRCRC")
            if t in "HVT":
                s += t + "\n"
                if t == "T": n, m = m, n
            else:
                s += ln(t, rng.randint(1, n if t == "R" else m), rng.choice([0, 100, rng.randint(0, 100), rng.randint(0, 5)]))
        return s
    if k == 10:
        n = inr(pick(size, rng, (3, 4), (5, 10), (16, 20)), 3, 20)
        kk = inr(rng.choice([1, 2, 10, rng.randint(1, 10)]), 1, 10)
        c = inr(rng.choice([0, 0, 1, 2, rng.randint(0, 10), 50]), 0, 50)
        lo, hi = rng.choice([(-9, 9), (-9, 9), (0, 9), (-9, 0), (-1, 1), (-3, 9)])
        return ln(n, kk, c) + rows(mat(rng, n, n, lo, hi))

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(101, make)
