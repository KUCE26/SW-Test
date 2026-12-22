from common import *

def make(k, size, rng):
    if k == 1:
        return ln(inr(rng.randint(1, 6), 1, 6))
    if k == 2:
        n = inr(pick(size, rng, (1, 5), (6, 12), (18, 20)), 1, 20)
        v = rng.choice([3, 10, 100])
        a = ints(rng, n, 1, v)
        sub = rng.sample(a, rng.randint(1, n))
        K = rng.choice([sum(sub)] * 4 + [rng.randint(1, 1000), sum(a), 1, 1000, sum(a) // 2])
        K = max(1, min(1000, K)); inr(a, 1, 100)
        return ln(n, K) + ln(a)
    if k == 3:
        return ln(rng.randint(1, 4), rng.randint(1, 5))
    if k == 4:
        n = inr(pick(size, rng, (1, 4), (5, 7), (8, 10)), 1, 10)
        K = inr(rng.randint(1, n), 1, n)
        a = rng.sample(range(1, rng.choice([12, 100]) + 1), n)
        inr(a, 1, 100); assert len(set(a)) == n
        return ln(n, K) + ln(a)
    if k == 5:
        n = inr(pick(size, rng, (1, 5), (6, 12), (18, 20)), 1, 20)
        v = rng.choice([4, 12, 100])
        a = ints(rng, n, 1, v)
        sub = rng.sample(a, rng.randint(1, n))
        K = rng.choice([sum(sub)] * 5 + [rng.randint(1, 2000), sum(a), 1, 2000, sum(a) + 1])
        K = max(1, min(2000, K)); inr(a, 1, 100)
        return ln(n, K) + ln(a)
    if k == 6:
        n = inr(pick(size, rng, (1, 5), (5, 8), (8, 10)), 1, 10)
        p = rng.choice([0, 0, .08, .15, .25, .4])
        g = [[1 if rng.random() < p else 0 for _ in range(n)] for _ in range(n)]
        return ln(n) + rows(g)
    if k == 7:
        n = inr(pick(size, rng, (2, 4), (5, 6), (7, 9)), 2, 9)
        K = inr(rng.choice([0, 1, n - 1, rng.randint(0, n - 1)]), 0, n - 1)
        a = ints(rng, n, 0, 9)
        inr(a, 0, 9)
        return ln(n, K) + ln(a)
    if k == 8:
        n = inr(pick(size, rng, (1, 4), (5, 7), (8, 10)), 1, 10)
        v = rng.choice([3, 20, 100])
        g = mat(rng, n, n, 1, v)
        p = rng.choice([0, 0, .2, .5, .7])
        for r in g:
            for j in range(n):
                if rng.random() < p: r[j] = -1
        assert all(x == -1 or 1 <= x <= 100 for r in g for x in r)
        return ln(n) + rows(g)
    if k == 9:
        n = inr(pick(size, rng, (1, 4), (5, 7), (8, 10)), 1, 10)
        allp = pairs(n)
        # 답이 존재하는 색칠을 먼저 정하고 그에 맞게 만든다
        K = rng.randint(1, n)
        col = [rng.randint(1, K) for _ in range(n)]
        diff = [p for p in allp if col[p[0] - 1] != col[p[1] - 1]]
        same = [p for p in allp if col[p[0] - 1] == col[p[1] - 1]]
        M = int(len(diff) * rng.choice([.2, .5, .8, 1]))
        S = min(len(same), rng.choice([0, 0, 1, 2, 4]))
        e, t = rng.sample(diff, M), rng.sample(same, S)
        F = rng.choice([0, 0, 1, 2, rng.randint(0, n)]); F = min(F, n)
        fr = rng.sample(range(1, n + 1), F)
        fx = [[v, col[v - 1]] for v in fr]
        if rng.random() < .3 and allp:
            bad = rng.choice(["both", "fix", "rand"])
            if bad == "both" and e:
                t = t[:44] + [rng.choice(e)]
            elif bad == "fix" and fx:
                rng.choice(fx)[1] = rng.randint(1, n)
            else:
                e = rng.sample(allp, min(len(allp), rng.randint(0, 45)))
        inr(len(e), 0, 45); inr(len(t), 0, 45); inr(len(fx), 0, n)
        assert len({v for v, x in fx}) == len(fx)
        inr([x for v, x in fx], 1, n)
        return ln(n, len(e), len(t), len(fx)) + rows(e) + rows(t) + rows(fx)
    if k == 10:
        h, w = [inr(pick(size, rng, (1, 3), (2, 4), (4, 5)), 1, 5) for _ in range(2)]
        K = inr(rng.randint(0, 2), 0, 2)
        p = rng.choice([0, 0, .1, .25, .45, 1 if size == "s" else .15])
        g = [[1 if rng.random() < p else 0 for _ in range(w)] for _ in range(h)]
        return ln(h, w, K) + rows(g)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(107, make)
