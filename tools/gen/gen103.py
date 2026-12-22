from common import *

def make(k, size, rng):
    if k == 1:
        n = inr(pick(size, rng, (1, 6), (7, 40), (70, 100)), 1, 100)
        w = rng.choice([.1, .3, .5, .8])
        return "".join("R" if rng.random() < w else "F" for _ in range(n)) + "\n"
    if k == 2:
        n, m = [pick(size, rng, (1, 4), (5, 20), (60, 100)) for _ in range(2)]
        r, c = rng.randrange(n), rng.randrange(m)
        d = rng.randrange(4)
        kk = rng.choice([0, 1, rng.randint(0, 10), rng.randint(0, 120), 1000])
        inr(n, 1, 100); inr(m, 1, 100); inr(kk, 0, 1000)
        return ln(n, m) + ln(r, c, d, kk)
    if k == 3:
        n, m = [inr(pick(size, rng, (1, 4), (5, 10), (15, 20)), 1, 20) for _ in range(2)]
        p = rng.choice([0, .1, .25, .5])
        g = chars(rng, n, m, {"#": p, ".": 1 - p})
        r, c = rng.randrange(n), rng.randrange(m)
        g[r][c] = "."
        cl = inr(pick(size, rng, (1, 8), (10, 60), (150, 200)), 1, 200)
        w = [rng.choice([1, 1, 3, 5]) for _ in range(4)]
        return ln(n, m) + strs(g) + ln(r + 1, c + 1) + "".join(rng.choices("UDLR", w, k=cl)) + "\n"
    if k == 4:
        n = inr(pick(size, rng, (1, 4), (5, 12), (15, 20)), 1, 20)
        c = inr(pick(size, rng, (1, 10), (11, 100), (500, 1000)), 1, 1000)
        K = rng.choice([1, 2, n, max(1, n - 1), rng.randint(1, 50), 1000000000, rng.randint(1, 1000000000)])
        T = rng.choice([1, 2, 1000, rng.randint(1, 10), rng.randint(1, min(1000, c))])
        inr(K, 1, 10 ** 9); inr(T, 1, 1000)
        return ln(n, c, K, T)
    if k == 5:
        n, m = [inr(pick(size, rng, (1, 4), (5, 10), (15, 20)), 1, 20) for _ in range(2)]
        a, b = rng.choice([0, .05, .2]), rng.choice([.2, .4, .7])
        g = chars(rng, n, m, {".": 1 - a - b, "#": a + 1e-9, "A": b / 2, rng.choice("BCZ"): b / 2})
        return ln(n, m) + strs(g)
    if k == 6:
        n = inr(pick(size, rng, (2, 3), (4, 8), (9, 20)), 2, 20)
        kk = inr(rng.randint(1, min(50, n * n)) if size != "l" else min(n * n, rng.randint(35, 50)), 1, 50)
        t = inr(pick(size, rng, (1, 4), (5, 30), (60, 100)), 1, 100)
        s = ln(n, kk, t)
        for c in rng.sample(range(n * n), kk):
            w = inr(rng.choice([1, 100, rng.randint(1, 100)]), 1, 100)
            s += ln(c // n + 1, c % n + 1, w, rng.randrange(4))
        return s
    if k == 7:
        n, m = [inr(pick(size, rng, (1, 4), (4, 10), (10, 20)), 1, 20) for _ in range(2)]
        G = inr(rng.choice([1, 2, 3, rng.randint(1, 10), rng.randint(1, 100), 100]), 1, 100)
        L = inr(pick(size, rng, (1, 10), (15, 80), (200, 400)), 1, 400)
        if rng.random() < .65:  # 부딪히지 않고 오래 도는 명령 만들기
            dr, dc = [-1, 0, 1, 0], [0, 1, 0, -1]
            body, d, cmd = [(0, 0)], 1, ""
            for t in range(1, L + 1):
                ok = []
                occ = set(body if t % G == 0 else body[:-1])
                for ch, dd in (("S", 0), ("L", 3), ("R", 1)):
                    nd = (d + dd) % 4
                    p = (body[0][0] + dr[nd], body[0][1] + dc[nd])
                    if 0 <= p[0] < n and 0 <= p[1] < m and p not in occ:
                        ok.append((ch, nd, p))
                if not ok or rng.random() < .004:
                    cmd += rng.choice("SLR")
                    cmd += "".join(rng.choice("SLR") for _ in range(rng.choice([0, L - t])))
                    break
                pref = [o for o in ok if o[0] == "S"]
                ch, d, p = pref[0] if pref and rng.random() < .6 else rng.choice(ok)
                cmd += ch
                body = [p] + (body if t % G == 0 else body[:-1])
        else:
            cmd = "".join(rng.choices("SLR", [6, 1, 1], k=L))
        inr(len(cmd), 1, 400)
        return ln(n, m, G) + cmd + "\n"
    if k == 8:
        n = inr(pick(size, rng, (1, 3), (4, 7), (8, 10)), 1, 10)
        q = inr(pick(size, rng, (1, 3), (3, 8), (15, 20)), 1, 20)
        s = ln(n, q) + rows(mat(rng, n, n, 0, 999))
        for _ in range(q):
            L = inr(rng.choice([1, n, rng.randint(1, n), rng.randint(min(2, n), n)]), 1, n)
            s += ln(rng.randint(1, n - L + 1), rng.randint(1, n - L + 1), L, rng.choice([1, -1]))
        return s
    if k == 9:
        n, m = [inr(pick(size, rng, (1, 3), (3, 7), (8, 10)), 1, 10) for _ in range(2)]
        t = inr(pick(size, rng, (1, 4), (5, 30), (50, 100)), 1, 100)
        D = rng.choice([4, 4, 5, rng.randint(4, 20), 100])
        E = rng.choice([0, 0, 1, rng.randint(0, 10), rng.randint(0, 100)])
        S = rng.choice([0, rng.randint(0, 100), 100])
        g = mat(rng, n, m, 0, rng.choice([20, 100, 1000]))
        p = rng.choice([0, 0, .15, .3, 1 if size == "s" else .2])
        for r in g:
            for j in range(m):
                if rng.random() < p: r[j] = -1
        free = [(i + 1, j + 1) for i in range(n) for j in range(m) if g[i][j] != -1]
        P = rng.randint(0, min(5, len(free)))
        inr(D, 4, 100); inr(E, 0, 100); inr(S, 0, 100); inr(g, -1, 1000)
        return ln(n, m, t) + ln(D, E, S, P) + rows(g) + rows(rng.sample(free, P))
    if k == 10:
        n = inr(pick(size, rng, (2, 4), (5, 9), (12, 15)), 2, 15)
        t = inr(pick(size, rng, (1, 6), (7, 40), (100, 200)), 1, 200)
        g = chars(rng, n, n, {".": rng.choice([4, 8]), "#": rng.choice([0, .7, 1.5]), "*": rng.choice([1, 3]),
                              "^": .25, ">": .25, "v": .25, "<": .25})
        r, c = rng.randrange(n), rng.randrange(n)
        g[r][c] = "."
        return ln(n, t) + strs(g) + ln(r + 1, c + 1, rng.randrange(4))

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(103, make)
