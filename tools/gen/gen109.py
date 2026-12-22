from common import *

def make(k, size, rng):
    if k == 1:
        n = inr(pick(size, rng, (1, 5), (6, 40), (150, 220)), 1, 1000)
        ids = rng.sample(range(1, rng.choice([n * 2 + 1, 1000001])), n)
        sc = ints(rng, n, 0, rng.choice([3, 100, 1000]))
        inr(ids, 1, 10 ** 6); inr(sc, 0, 1000); assert len(set(ids)) == n
        return ln(n) + rows(zip(ids, sc))
    if k == 2:
        M = pick(size, rng, (0, 120), (121, 100000), (100000, 10 ** 9))
        if rng.random() < .15: M = rng.choice([0, 1, 9, 10, 49, 50, 99, 100, 499, 500, 999999999, 10 ** 9])
        return ln(inr(M, 0, 10 ** 9))
    if k == 3:
        n = inr(pick(size, rng, (1, 6), (7, 40), (150, 200)), 1, 100000)
        T = rng.choice([8, 30, 1000, 10 ** 9])
        iv = []
        for _ in range(n):
            a, b = rng.sample(range(T + 1), 2)
            a, b = min(a, b), max(a, b)
            if rng.random() < .7: b = min(b, a + rng.randint(1, max(1, T // rng.choice([3, 10, n + 1]))))
            assert 0 <= a < b <= 10 ** 9
            iv.append((a, b))
        return ln(n) + rows(iv)
    if k == 4:
        n = inr(pick(size, rng, (1, 5), (6, 40), (100, 110)), 1, 100000)
        v = rng.choice([10, 1000, 10 ** 9])
        a, b = ints(rng, n, 1, v), ints(rng, n, 1, v)
        if rng.random() < .1: b = a[:]; rng.shuffle(b)
        inr(a + b, 1, 10 ** 9)
        return ln(n) + ln(a) + ln(b)
    if k == 5:
        n = inr(pick(size, rng, (1, 6), (7, 60), (400, 500)), 1, 10000)
        a = inr(ints(rng, n, 1, rng.choice([5, 100, 1000])), 1, 1000)
        return ln(n) + ln(a)
    if k == 6:
        n = inr(pick(size, rng, (1, 5), (6, 30), (70, 100)), 1, 100)
        mode = rng.choice(["rand", "small", "prefix", "prefix", "zero"])
        base = rng.choice([1, 3, 9, 12, 30, 121])
        a = []
        for _ in range(n):
            if mode == "zero": a.append(0 if rng.random() < .9 or rng.random() < .5 else rng.randint(1, 9))
            elif mode == "small": a.append(rng.randint(0, 20))
            elif mode == "prefix":
                s = str(base) * rng.randint(1, 3) + rng.choice(["", "", "0", "1", "3", "9"])
                a.append(int(s[:9]))
            else: a.append(rng.choice([rng.randint(0, 10 ** 9), rng.randint(0, 1000)]))
        if mode == "zero" and rng.random() < .6: a = [0] * n
        inr(a, 0, 10 ** 9)
        return ln(n) + ln(a)
    if k == 7:
        n = pick(size, rng, (1, 6), (7, 40), (100, 120))
        L = rng.choice([1, 10, 100, 1000, 10 ** 9]) if size != "s" else rng.randint(1, 15)
        iv = []
        if rng.random() < .65:  # 덮을 수 있게
            x = 0
            step = max(1, L // rng.randint(1, max(1, n)))
            while x < L and len(iv) < n:
                e = min(L, x + rng.randint(1, step * 2))
                if len(iv) == n - 1: e = L
                iv.append((max(0, x - rng.randint(0, step) * rng.randint(0, 1)), min(10 ** 9, e + (rng.randint(0, 3) if e == L else 0))))
                x = e
            if rng.random() < .1 and len(iv) > 1: iv.pop(rng.randrange(len(iv)))
        while len(iv) < n:
            a = rng.randint(0, min(10 ** 9 - 1, L))
            b = min(10 ** 9, a + rng.randint(1, max(1, L // rng.choice([2, 5, 20]))))
            iv.append((a, b))
        rng.shuffle(iv)
        assert all(0 <= a < b <= 10 ** 9 for a, b in iv)
        return ln(len(iv), inr(L, 1, 10 ** 9)) + rows(iv)
    if k == 8:
        a_, b_ = [inr(pick(size, rng, (1, 4), (5, 40), (80, 110)), 1, 100000) for _ in range(2)]
        W = inr(rng.choice([2, 10, 100, 1000, 10 ** 9]), 1, 10 ** 9)
        lo = rng.choice([1, 1, max(1, W // 3), max(1, W // 2)])
        hi = rng.choice([W, W, max(1, W // 2), max(1, W - 1)])
        hi = max(lo, hi)
        x = [rng.randint(lo, hi) for _ in range(a_)]
        y = [rng.randint(lo, hi) for _ in range(b_)]
        inr(x + y, 1, W)
        return ln(a_, b_, W) + ln(x) + ln(y)
    if k == 9:
        n = inr(pick(size, rng, (1, 6), (7, 40), (200, 250)), 1, 1000)
        D = inr(pick(size, rng, (1, 5), (3, 20), (20, 100)), 1, 1000)
        K = inr(rng.choice([1, 1, 2, 3, 10]), 1, 10)
        B = rng.choice([0, 0, rng.randint(0, D), rng.randint(0, D // 2), D if size == "s" else 1])
        B = min(B, D, 100)
        br = rng.sample(range(1, D + 1), B)
        jobs = [(rng.randint(1, D), rng.choice([rng.randint(1, 10000), rng.randint(1, 100)])) for _ in range(n)]
        assert len(set(br)) == B
        return ln(n, D, K, B) + (ln(br) if B else "0\n") + rows(jobs)
    if k == 10:
        n = inr(pick(size, rng, (1, 6), (7, 40), (150, 200)), 1, 1000)
        v = rng.choice([5, 100, 1000])
        p = rng.choice([0, 1, .3, .5, .7])
        h = [(rng.randint(1, v), rng.randint(1, v), 1 if rng.random() < p else 0) for _ in range(n)]
        return ln(n) + rows(h)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(109, make)
