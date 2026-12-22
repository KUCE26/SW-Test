from common import *

def parent_line(par, n):
    return ln([par[i] for i in range(2, n + 1)]) if n >= 2 else ""

def make(k, size, rng):
    if k == 1:
        n = inr(pick(size, rng, (1, 7), (8, 60), (300, 450)), 1, 1000)
        q = inr(pick(size, rng, (1, 5), (6, 30), (80, 100)), 1, 100)
        par = tree_parents(rng, n)
        return ln(n, q) + parent_line(par, n) + ln([rng.choice([1, n, rng.randint(1, n), rng.randint(1, n)]) for _ in range(q)])
    if k == 2:
        n = inr(pick(size, rng, (1, 6), (7, 40), (100, 100000)), 1, 100000)
        q = inr(pick(size, rng, (1, 8), (9, 50), (150, 200)), 1, 100000)
        used = list(range(1, n + 1)) if n <= 200 else rng.sample(range(1, n + 1), 60) + [1, n]
        w = rng.choice([.3, .5, .7])
        cmds = [(0 if rng.random() < w else 1, rng.choice(used), rng.choice(used)) for _ in range(q)]
        i = q - 1
        cmds[i] = (1, cmds[i][1], cmds[i][2])
        return ln(n, q) + rows(cmds)
    if k == 3:
        n = inr(pick(size, rng, (1, 6), (7, 30), (70, 100)), 1, 100)
        shape = rng.choice(["rand", "rand", "left", "right", "full", "zig"])
        L, R = [0] * n, [0] * n
        for i in range(1, n):
            if shape == "full":
                p, side = (i - 1) // 2, (i - 1) % 2
            elif shape in ("left", "right"):
                p, side = i - 1, 0 if shape == "left" else 1
            elif shape == "zig":
                p, side = i - 1, i % 2
            else:
                p, side = rng.choice([(j, s) for j in range(i) for s in (0, 1) if (L, R)[s][j] == 0])
            (L, R)[side][p] = i
        lab = list(range(2, n + 1))
        if rng.random() < .7: rng.shuffle(lab)
        lab = [1] + lab
        tab = [None] * n
        for i in range(n):
            tab[lab[i] - 1] = (lab[L[i]] if L[i] else 0, lab[R[i]] if R[i] else 0)
        ch = [c for r in tab for c in r if c]
        assert sorted(ch) == list(range(2, n + 1))
        return ln(n) + rows(tab)
    if k == 4:
        n = inr(pick(size, rng, (1, 7), (8, 60), (250, 350)), 1, 10000)
        q = inr(pick(size, rng, (1, 5), (6, 30), (80, 150)), 1, 1000)
        par = tree_parents(rng, n)
        return ln(n, q) + parent_line(par, n) + ln([rng.choice([1, n, rng.randint(1, n), rng.randint(1, n)]) for _ in range(q)])
    if k == 5:
        n = inr(pick(size, rng, (1, 7), (8, 50), (100, 100000)), 1, 100000)
        m = pick(size, rng, (0, 8), (5, 60), (100, 200))
        used = list(range(1, n + 1)) if n <= 300 else rng.sample(range(1, n + 1), 150)
        e = [(rng.choice(used), rng.choice(used)) for _ in range(m)]
        inr(len(e), 0, 100000)
        return ln(n, m) + rows(e)
    if k == 6:
        n = inr(pick(size, rng, (1, 7), (8, 50), (250, 350)), 1, 1000)
        q = inr(pick(size, rng, (1, 6), (7, 30), (70, 100)), 1, 100)
        par = tree_parents(rng, n)
        s = ln(n, q) + parent_line(par, n)
        for _ in range(q):
            a = rng.randint(1, n)
            b = a if rng.random() < .1 else 1 if rng.random() < .1 else rng.randint(1, n)
            s += ln(a, b)
        return s
    if k == 7:
        n = inr(pick(size, rng, (1, 7), (8, 40), (100, 130)), 1, 10000)
        v = rng.choice([1, 10, 1000, 10 ** 9, 10 ** 9])
        e = [(c, p) if rng.random() < .5 else (p, c) for c, p in tree_parents(rng, n).items()]
        rng.shuffle(e)
        w = inr(ints(rng, len(e), 1, v), 1, 10 ** 9)
        return ln(n) + rows((a, b, c) for (a, b), c in zip(e, w))
    if k == 8:
        n = inr(pick(size, rng, (1, 6), (7, 40), (80, 100)), 1, 100000)
        q = inr(pick(size, rng, (1, 8), (9, 50), (150, 180)), 1, 100000)
        L = inr(rng.choice([1, n, rng.randint(1, n), rng.randint(1, min(n, 5)), (n + 1) // 2]), 1, n)
        a = inr(ints(rng, n, 0, rng.choice([10, 1000, 10 ** 9])), 0, 10 ** 9)
        cmds = []
        for _ in range(q):
            if rng.random() < .6: cmds.append((1, rng.randint(1, n), rng.randint(1, n)))
            else: cmds.append((2, rng.randint(1, n)))
        cmds[-1] = (2, rng.randint(1, n))
        return ln(n, q, L) + ln(a) + rows(cmds)
    if k == 9:
        n = inr(pick(size, rng, (1, 5), (6, 30), (50, 80)), 1, 1000)
        m = pick(size, rng, (0, 7), (5, 60), (80, 110)) if n > 1 else 0
        K = rng.choice([0, 0, 1, 2, rng.randint(0, n // 2)]) if n > 1 else 0
        v = rng.choice([10, 1000, 10 ** 9])
        p = rng.choice([0, .1, .5, .9, 1 if size == "s" else .3])
        cost = [-1 if rng.random() < p else rng.randint(0 if rng.random() < .2 else 1, v) for _ in range(n)]
        e = []
        if rng.random() < .5 and m >= n - 1:
            e = list(tree_parents(rng, n).items())
        while len(e) < m:
            e.append(tuple(rng.sample(range(1, n + 1), 2)))
        rng.shuffle(e)
        old = [rng.sample(range(1, n + 1), 2) for _ in range(K)]
        inr(cost, -1, 10 ** 9); inr(len(e), 0, 100000); inr(K, 0, 1000)
        assert all(a != b for a, b in e)
        return ln(n, len(e), K) + ln(cost) + rows((a, b, rng.randint(1, v)) for a, b in e) + rows(old)
    if k == 10:
        n = inr(pick(size, rng, (2, 6), (7, 40), (60, 100000)), 2, 100000)
        m = inr(pick(size, rng, (1, 8), (8, 60), (130, 180)), 1, 100000)
        used = list(range(1, n + 1)) if n <= 300 else [1, n] + rng.sample(range(2, n), 60)
        e = []
        if rng.random() < .65 and len(used) - 1 <= m:
            par = tree_parents(rng, len(used))
            lab = used[:]
            if rng.random() < .5: rng.shuffle(lab)
            e = [(lab[c - 1], lab[p - 1]) for c, p in par.items()]
        while len(e) < m:
            e.append(tuple(rng.sample(used, 2)))
        rng.shuffle(e)
        K = inr(rng.choice([1, m, rng.randint(1, m), rng.randint(1, min(m, 5)), (m + 1) // 2]), 1, m)
        order = rng.sample(range(1, m + 1), K)
        assert all(a != b for a, b in e) and len(set(order)) == K
        return ln(n, m, K) + rows(e) + ln(order)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(111, make)
