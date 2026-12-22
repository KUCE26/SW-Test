from common import *

def make(k, size, rng):
    if k == 1:
        n = inr(pick(size, rng, (1, 7), (8, 60), (250, 350)), 1, 1000)
        hi = rng.choice([max(20, n * 3), 100000])
        a = sorted(rng.sample(range(1, hi + 1), n))
        X = rng.choice(a) if rng.random() < .7 else rng.choice([1, 100000, rng.randint(1, hi), max(1, rng.choice(a) - 1)])
        inr(a, 1, 100000); inr(X, 1, 100000)
        return ln(n, X) + ln(a)
    if k == 2:
        n, q = [inr(pick(size, rng, (1, 6), (7, 50), (200, 300)), 1, 1000) for _ in range(2)]
        v = rng.choice([8, 100, 1000])
        a = sorted(ints(rng, n, 1, v))
        b = [rng.choice([rng.choice(a), rng.randint(1, min(1000, v + 2)), 1, 1000]) for _ in range(q)]
        inr(a + b, 1, 1000)
        return ln(n, q) + ln(a) + ln(b)
    if k == 3:
        n, q = [inr(pick(size, rng, (1, 7), (8, 50), (90, 110)), 1, 100000) for _ in range(2)]
        v = rng.choice([3, 20, 1000, 10 ** 9])
        a = [rng.randint(-v, v) for _ in range(n)]
        if rng.random() < .15: a = [rng.choice([-10 ** 9, 10 ** 9, 0]) for _ in range(n)]
        b = [rng.choice(a) if rng.random() < .7 else rng.choice([-10 ** 9, 10 ** 9, rng.randint(-v, v)]) for _ in range(q)]
        inr(a + b, -10 ** 9, 10 ** 9)
        return ln(n, q) + ln(a) + ln(b)
    if k == 4:
        n, q = [inr(pick(size, rng, (1, 7), (8, 40), (90, 120)), 1, 100000) for _ in range(2)]
        v = rng.choice([10, 1000, 10 ** 9])
        a = inr(ints(rng, n, -v, v), -10 ** 9, 10 ** 9)
        s = ln(n, q) + ln(a)
        for _ in range(q):
            x, y = sorted([rng.randint(1, n), rng.randint(1, n)])
            if rng.random() < .15: x, y = 1, n
            s += ln(x, y)
        return s
    if k == 5:
        n = inr(pick(size, rng, (2, 7), (8, 60), (180, 210)), 2, 100000)
        v = rng.choice([10, 1000, 10 ** 9])
        a = inr(ints(rng, n, -v, v), -10 ** 9, 10 ** 9)
        i, j = rng.sample(range(n), 2)
        T = rng.choice([a[i] + a[j], a[i] + a[j] + rng.choice([-1, 1]), rng.randint(-2 * v, 2 * v), 2000000000, -2000000000, 0])
        T = max(-2000000000, min(2000000000, T))
        return ln(n, T) + ln(a)
    if k == 6:
        n = inr(pick(size, rng, (1, 7), (8, 60), (200, 220)), 1, 100000)
        v = rng.choice([5, 100, 10 ** 9])
        a = inr(ints(rng, n, 1, v), 1, 10 ** 9)
        t = sum(a)
        S = rng.choice([1, t, t + 1, rng.randint(1, t), rng.randint(1, max(1, t // 4)), max(a), max(a) + 1, 10 ** 14])
        return ln(n, inr(S, 1, 10 ** 14)) + ln(a)
    if k == 7:
        n = inr(pick(size, rng, (1, 6), (7, 60), (200, 220)), 1, 100000)
        v = rng.choice([20, 1000, 10 ** 9])
        a = inr(ints(rng, n, 1, v), 1, 10 ** 9)
        K = rng.choice([1, 1, rng.randint(1, max(1, v // 4)), rng.randint(1, v), v, 10 ** 9])
        K = max(1, min(10 ** 9, K))
        t = sum(a)
        M = rng.choice([1, rng.randint(1, t), rng.randint(1, max(1, t // 3)), t, t + 1, max(a), 10 ** 14])
        return ln(n, inr(M, 1, 10 ** 14), K) + ln(a)
    if k == 8:
        n = inr(pick(size, rng, (2, 7), (8, 60), (180, 220)), 2, 100000)
        hi = rng.choice([n + 3, 1000, 10 ** 9])
        a = rng.sample(range(0, hi + 1), n)
        K = inr(rng.choice([2, n, rng.randint(2, n), rng.randint(2, min(n, 6))]), 2, n)
        P = rng.choice([min(a), max(a), rng.choice(a), rng.choice(a)])
        assert len(set(a)) == n and P in a; inr(a, 0, 10 ** 9)
        return ln(n, K, P) + ln(a)
    if k == 9:
        n = inr(pick(size, rng, (1, 8), (9, 80), (300, 500)), 1, 100000)
        kinds = rng.choice([2, 3, 6, 30])
        base = rng.choice([0, 0, 10 ** 9 - kinds]) if n < 200 else 0
        p = rng.choice([0, .1, .3, .6])
        a = [0 if rng.random() < p else base + rng.randint(1, kinds) for _ in range(n)]
        if rng.random() < .06: a = [0] * n
        K = inr(rng.choice([1, 1, 2, 3, rng.randint(1, min(n, kinds))]) if n >= 3 else 1, 1, n)
        J = inr(min(n, rng.choice([0, 0, 1, 2, rng.randint(0, n // 3)])), 0, n)
        inr(a, 0, 10 ** 9)
        return ln(n, K, J) + ln(a)
    if k == 10:
        n = pick(size, rng, (1, 6), (7, 300), (1000, 100000))
        m = pick(size, rng, (1, 6), (7, 1000), (10000, 10 ** 9))
        D = rng.choice([2, 2, 3, rng.randint(2, 10), rng.randint(2, max(2, min(10 ** 6, n))), 10 ** 6])
        tot = (n - n // D) * m
        K = rng.choice([1, tot, rng.randint(1, tot), rng.randint(1, tot), rng.randint(1, min(tot, 100)), (tot + 1) // 2])
        inr(n, 1, 100000); inr(m, 1, 10 ** 9); inr(D, 2, 10 ** 6); inr(K, 1, tot)
        return ln(n, m, D, K)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(110, make)
