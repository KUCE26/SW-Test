from common import *

def make(k, size, rng):
    if k == 1:
        return ln(inr(rng.randint(1, 30), 1, 30))
    if k == 2:
        n = inr(pick(size, rng, (1, 6), (7, 50), (400, 600)), 1, 1000)
        lo, hi = rng.choice([(-100, 100), (-100, 100), (-100, -1), (0, 100), (-9, 3)])
        if n > 500: lo, hi = max(lo, -50), min(hi, 50) if hi > 0 else hi
        a = ints(rng, n, lo, hi)
        inr(a, -100, 100)
        return ln(n) + ln(a)
    if k in (3, 4):
        n = inr(pick(size, rng, (1, 7), (8, 50), (400, 500)), 1, 10000)
        if k == 3:
            a = inr(ints(rng, n, 0, rng.choice([1, 10, 1000])), 0, 1000)
        else:
            lo, hi = rng.choice([(-1000, 1000), (-99, 99), (-1000, -1), (0, 1000), (-500, 100), (-10, 30)])
            a = inr(ints(rng, n, lo, hi), -1000, 1000)
        return ln(n) + ln(a)
    if k == 5:
        n, m = [inr(pick(size, rng, (1, 4), (5, 14), (25, 34)), 1, 100) for _ in range(2)]
        if size == "l" and rng.random() < .2: n, m = rng.choice([(100, 12), (12, 100), (1, 100), (100, 1)])
        g = mat(rng, n, m, 0, 9)
        inr(g, 0, 9)
        return ln(n, m) + rows(g)
    if k == 6:
        n = inr(pick(size, rng, (1, 4), (5, 20), (60, 100)), 1, 100)
        wv = rng.choice([8, 30, 200, 1000])
        it = [[rng.randint(1, wv), rng.randint(1, 1000)] for _ in range(n)]
        t = sum(a for a, b in it)
        W = rng.choice([rng.randint(1, max(1, t // 2)), rng.randint(1, max(1, t)), (it[0][0] + 1) // 2, 1000, 1, rng.randint(1, wv)])
        W = max(1, min(1000, W)); inr(it, 1, 1000)
        return ln(n, W) + rows(it)
    if k == 7:
        n = inr(pick(size, rng, (1, 7), (8, 50), (300, 450)), 1, 1000)
        v = rng.choice([10, 100, 10000])
        a = ints(rng, n, 1, v)
        if rng.random() < .25:
            a = [max(1, min(10000, i * rng.choice([1, 3]) // 1 + rng.randint(1, 8))) for i in range(n)]
        D = rng.choice([1, 2, rng.randint(1, 20), rng.randint(1, v), 10000])
        inr(a, 1, 10000); inr(D, 1, 10000)
        return ln(n, D) + ln(a)
    if k == 8:
        a_, b_ = [pick(size, rng, (1, 7), (8, 60), (700, 1000)) for _ in range(2)]
        al = rng.choice(["ab", "abce", "aeiou", "bcdfg", "abcdefghijklmnopqrstuvwxyz"])
        al2 = al
        if rng.random() < .1: al, al2 = "abc", "xyz"
        s = "".join(rng.choice(al) for _ in range(a_))
        t = "".join(rng.choice(al2) for _ in range(b_))
        if rng.random() < .08: t = s[:1000]
        inr(len(s), 1, 1000); inr(len(t), 1, 1000)
        return s + "\n" + t + "\n"
    if k == 9:
        n = inr(pick(size, rng, (1, 5), (6, 25), (80, 100)), 1, 100)
        a = inr(ints(rng, n, 1, rng.choice([5, 100, 1000])), 1, 1000)
        return ln(n) + ln(a)
    if k == 10:
        n = inr(pick(size, rng, (2, 4), (5, 8), (10, 12)), 2, 12)
        p = rng.choice([0, 0, .15, .35, .6])
        v = rng.choice([5, 100, 1000])
        g = [[0 if i == j or rng.random() < p else rng.randint(1, v) for j in range(n)] for i in range(n)]
        M = 0 if n < 3 else inr(rng.choice([0, 1, 2, 3, rng.randint(0, min(20, n))]), 0, 20)
        order = list(range(2, n + 1)); rng.shuffle(order)
        cons = []
        for _ in range(M):
            a, b = sorted(rng.sample(range(n - 1), 2))
            x, y = order[a], order[b]
            if rng.random() < .04: x, y = y, x
            cons.append((x, y))
        assert all(2 <= a <= n and 2 <= b <= n and a != b for a, b in cons); inr(g, 0, 1000)
        return ln(n, len(cons)) + rows(g) + rows(cons)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(108, make)
