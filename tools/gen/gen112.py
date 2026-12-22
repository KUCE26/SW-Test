from common import *

def dag_edges(rng, n, m, cycle, unique=True):
    order = list(range(1, n + 1))
    if rng.random() < .8: rng.shuffle(order)
    e, seen = [], set()
    if n >= 2:
        m = min(m, n * (n - 1) // 2)
        while len(e) < m:
            i, j = sorted(rng.sample(range(n), 2))
            p = (order[i], order[j])
            if unique and p in seen: continue
            seen.add(p); e.append(p)
        if cycle and e:
            a, b = rng.choice(e)
            if len(e) >= 2 and rng.random() < .5:
                for x, y in e:
                    if x == b: b = y; break
            if (b, a) not in seen:
                e[rng.randrange(len(e))] = (b, a) if rng.random() < .5 else e[0]
                e = e[:-1] + [(b, a)]
    if unique:
        e = list(dict.fromkeys(e))
    rng.shuffle(e)
    assert all(a != b for a, b in e)
    return e

def wedges(rng, n, m, v):
    res = []
    if n < 2: return res
    for _ in range(m):
        a, b = rng.sample(range(1, n + 1), 2)
        res.append((a, b, rng.choice([1, v, rng.randint(1, v), rng.randint(1, v)])))
    return res

def chain(rng, n, v, a, b):
    """a 에서 b 로 가는 길 하나."""
    mid = rng.sample([x for x in range(1, n + 1) if x not in (a, b)], rng.randint(0, max(0, min(n - 2, 8))))
    path = [a] + mid + [b]
    return [(x, y, rng.randint(1, v)) for x, y in zip(path, path[1:]) if x != y]

def make(k, size, rng):
    if k == 1:
        q = inr(pick(size, rng, (1, 8), (9, 60), (200, 250)), 1, 100000)
        v = rng.choice([3, 100, 10 ** 9])
        w = rng.choice([.4, .5, .65, .8])
        c = [f"1 {rng.randint(1, v)}" if rng.random() < w else "2" for _ in range(q)]
        if "2" not in c: c[-1] = "2"
        return ln(q) + "".join(x + "\n" for x in c)
    if k == 2:
        n = inr(pick(size, rng, (1, 7), (8, 40), (100, 200)), 1, 1000)
        m = pick(size, rng, (0, 8), (4, 60), (100, 220))
        e = dag_edges(rng, n, m, rng.random() < .25)
        return ln(n, len(e)) + rows(e)
    if k == 3:
        n = inr(pick(size, rng, (1, 7), (8, 60), (180, 220)), 1, 100000)
        K = inr(rng.choice([1, 2, 3, n, rng.randint(1, n), (n + 1) // 2]), 1, 100000)
        K = min(K, n)
        a = inr(ints(rng, n, 1, rng.choice([5, 100, 10 ** 9])), 1, 10 ** 9)
        if rng.random() < .2: a.sort(reverse=rng.random() < .5)
        return ln(n, K) + ln(a)
    if k == 4:
        n = inr(pick(size, rng, (1, 7), (8, 60), (200, 220)), 1, 100000)
        a = inr(ints(rng, n, 1, rng.choice([5, 1000, 10 ** 9])), 1, 10 ** 9)
        return ln(n) + ln(a)
    if k == 5:
        n = inr(pick(size, rng, (1, 7), (8, 40), (80, 100000)), 1, 100000)
        m = pick(size, rng, (0, 8), (4, 60), (100, 180))
        if n > 400:
            used = rng.sample(range(1, 40), 30)
            e = [(used[a - 1], used[b - 1]) for a, b in dag_edges(rng, 30, m, rng.random() < .25, False)]
            n = rng.randint(80, 200)
        else:
            e = dag_edges(rng, n, m, rng.random() < .25, unique=False)
        if e and rng.random() < .4: e += [rng.choice(e) for _ in range(rng.randint(1, 4))]
        inr(len(e), 0, 100000); assert all(1 <= a <= n and 1 <= b <= n for a, b in e)
        return ln(n, len(e)) + rows(e)
    if k == 6:
        n = inr(pick(size, rng, (2, 5), (6, 30), (30, 60)), 2, 10000)
        v = rng.choice([1, 10, 10 ** 9])
        S, E = rng.sample(range(1, n + 1), 2)
        e = wedges(rng, n, pick(size, rng, (0, 7), (5, 60), (80, 120)), v)
        t = rng.random()
        if t < .5: e += chain(rng, n, v, S, E) + chain(rng, n, v, E, S)
        elif t < .65: e += chain(rng, n, v, S, E)
        rng.shuffle(e)
        inr(len(e), 0, 100000)
        return ln(n, len(e), S, E) + rows(e)
    if k == 7:
        n, m = [inr(pick(size, rng, (1, 4), (5, 14), (20, 22)), 1, 100) for _ in range(2)]
        g = mat(rng, n, m, 0, rng.choice([1, 9, 1000 if n * m <= 450 else 99]))
        if rng.random() < .3 and n > 2 and m > 2:
            g = [[0] * m for _ in range(n)]
            for i in range(1, n, 2):
                g[i] = [1000 if n * m <= 400 else 50] * m
                g[i][m - 1 if i % 4 == 1 else 0] = 0
        inr(g, 0, 1000)
        return ln(n, m) + rows(g)
    if k == 8:
        n = inr(pick(size, rng, (1, 5), (6, 20), (30, 100)), 1, 100)
        v = rng.choice([1, 10, 10 ** 9])
        e = wedges(rng, n, pick(size, rng, (0, 8), (8, 60), (100, 140)), v)
        if n > 1 and rng.random() < .35:
            ring = rng.sample(range(1, n + 1), min(n, 40))
            e += [(a, b, rng.randint(1, v)) for a, b in zip(ring, ring[1:] + ring[:1])]
        F = inr(pick(size, rng, (1, 4), (1, 10), (2, 40)), 1, 100)
        fr = [rng.randint(1, n) for _ in range(F)]
        inr(len(e), 0, 10000)
        return ln(n, len(e), F) + rows(e) + ln(fr)
    if k == 9:
        n = inr(pick(size, rng, (1, 6), (7, 30), (50, 70)), 1, 100000)
        v = rng.choice([3, 100, 10 ** 9])
        m = pick(size, rng, (0, 8), (4, 50), (60, 90)) if n > 1 else 0
        e = dag_edges(rng, n, m, rng.random() < .2, unique=False)
        items = [(rng.choice([0, rng.randint(0, v)]), rng.randint(1, v)) for _ in range(n)]
        inr([x for x, y in items], 0, 10 ** 9); inr([y for x, y in items], 1, 10 ** 9)
        return ln(n, len(e)) + rows(items) + rows((a, b, rng.choice([0, rng.randint(0, v)])) for a, b in e)
    if k == 10:
        n = inr(pick(size, rng, (2, 6), (7, 30), (40, 80)), 2, 10000)
        v = rng.choice([1, 10, 10 ** 9])
        e = wedges(rng, n, pick(size, rng, (0, 8), (5, 60), (80, 120)), v)
        if rng.random() < .65: e += chain(rng, n, v, 1, n)
        rng.shuffle(e)
        K = inr(rng.choice([0, 1, 1, 2, min(n, 4), n if n <= 30 else 3]), 0, n)
        t = rng.sample(range(1, n + 1), K)
        inr(len(e), 0, 100000)
        return ln(n, len(e), K) + (ln(t) if K else "") + rows(e)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(112, make)
