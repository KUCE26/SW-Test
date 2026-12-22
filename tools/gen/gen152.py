"""set152 채점 입력"""
def make(k, size, rng):
    r = rng; s, m = size == "s", size == "m"
    if k == 1:
        return f"{r.choice([r.randint(0, 200)]) if s else r.randint(200, 90000) if m else r.choice([1000000, 3600 * r.randint(1, 277), r.randint(90000, 1000000)])}\n"
    if k == 2:
        lo, hi = (1, 100) if s else (1000, 100000) if m else (46000, 1000000)
        return f"{r.randint(lo, hi)} {r.randint(lo, hi)}\n"
    if k == 3:
        kk = r.choice([1, 1000, r.randint(1, 20), r.randint(1, 1000)])
        n = r.randint(0, 50) if s else r.randint(50, 100000) if m else r.choice([10**9, r.randint(10**8, 10**9)])
        if r.random() < .25: n -= n % kk
        return f"{n} {kk}\n"
    if k == 4:
        v = r.randint(0, 200) if s else r.randint(200, 10**6) if m else r.choice([5 * 10**8, r.randint(2 * 10**8, 5 * 10**8)])
        return f"{v * 10}\n"
    if k == 5:
        n = r.randint(1, 10) if s else r.randint(10, 1000) if m else r.randint(100000, 10**6)
        st = r.choice([1, n, r.randint(1, n)])
        K = r.randint(-30, 30) if s else r.randint(-10**6, 10**6) if m else r.choice([10**12, -10**12, r.randint(-10**12, 10**12)])
        return f"{n} {st} {K}\n"
    t = r.randint(1, 3) if s else r.randint(4, 10) if m else 30
    out = f"{t}\n"
    for _ in range(t):
        hi = 30 if s else 1000 if m else 10**6
        w, h = r.randint(1, hi), r.randint(1, hi); a = r.randint(1, 7 if s else 1000); P = r.randint(1, 9 if s else 1000); c = r.randint(1, 1000)
        cost = -(-(-(-w // a) * -(-h // a)) // P) * c
        B = r.choice([cost, max(0, cost - 1), 0, r.randint(0, 10**15), cost + r.randint(0, 100)])
        out += f"{w} {h} {a} {P} {c} {B}\n"
    return out
def check(k, x):
    v = list(map(int, x.split()))
    if k == 1: assert len(v) == 1 and 0 <= v[0] <= 10**6
    elif k == 2: assert len(v) == 2 and all(1 <= a <= 10**6 for a in v)
    elif k == 3: assert len(v) == 2 and 0 <= v[0] <= 10**9 and 1 <= v[1] <= 1000
    elif k == 4: assert len(v) == 1 and 0 <= v[0] <= 5 * 10**9 and v[0] % 10 == 0
    elif k == 5: n, s, K = v; assert 1 <= n <= 10**6 and 1 <= s <= n and abs(K) <= 10**12
    else:
        t = v[0]; assert 1 <= t <= 30 and len(v) == 1 + 6 * t
        for i in range(t):
            w, h, a, P, c, B = v[1 + 6 * i:7 + 6 * i]
            assert 1 <= w <= 10**6 and 1 <= h <= 10**6 and all(1 <= y <= 1000 for y in (a, P, c)) and 0 <= B <= 10**15
