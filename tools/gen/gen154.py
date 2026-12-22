"""set154 채점 입력"""
def make(k, size, rng):
    r = rng; s, m = size == "s", size == "m"
    if k == 1:
        hi = 9 if s else 100 if m else 1000
        return " ".join(str(r.randint(1, hi)) for _ in range(3)) + "\n"
    if k == 2:
        hi = 5 if s else 100 if m else 1000
        return " ".join(str(r.choice([hi, -hi, r.randint(-hi, hi), r.randint(-hi, hi)])) for _ in range(3)) + "\n"
    if k == 3:
        hi = 20 if s else 500 if m else 10000
        a = r.randint(0, hi); b = a if r.random() < .25 else r.randint(0, hi)
        return f"{a} {b} {r.randint(0, hi)}\n"
    if k == 4:
        if s: a = r.randint(1, 100); b = a + r.randint(0, 40)
        elif m: a = r.randint(100, 20000); b = a + r.randint(100, 5000)
        else: a = r.randint(1, 5000); b = r.randint(60000, 100000)
        return f"{a} {b}\n"
    if k == 5:
        n = r.randint(1, 4) if s else r.randint(4, 20) if m else r.randint(40, 50)
        hi = 10**9
        g = r.choice([1, r.randint(2, 30), r.randint(1000, 10**7)])
        top = 10 if s else min(1000 if m else hi // g, hi // g)
        return f"{n}\n" + " ".join(str(g * r.randint(1, top)) for _ in range(n)) + "\n"
    n = r.randint(1, 6) if s else r.randint(10, 40) if m else 100
    v = r.choice([0, r.randint(1, 100)]) if s else r.randint(100, 10**6) if m else r.choice([10**9, 999999999, r.randint(10**8, 10**9)])
    pool = r.choice(["AMRS", "AAMRS", "MMARS"])
    return f"{v} {n}\n" + "".join(f"{r.choice(pool)} {r.choice([0, 1, r.randint(0, 20), r.randint(0, 1000), 1000])}\n" for _ in range(n))
def check(k, x):
    t = x.split()
    if k == 6:
        v, n = int(t[0]), int(t[1]); assert 0 <= v <= 10**9 and 1 <= n <= 100 and len(t) == 2 + 2 * n
        assert all(c in "AMRS" and len(c) == 1 for c in t[2::2]) and all(0 <= int(a) <= 1000 for a in t[3::2]); return
    v = list(map(int, t))
    if k == 1: assert len(v) == 3 and all(1 <= a <= 1000 for a in v)
    elif k == 2: assert len(v) == 3 and all(abs(a) <= 1000 for a in v)
    elif k == 3: assert len(v) == 3 and all(0 <= a <= 10000 for a in v)
    elif k == 4: a, b = v; assert 1 <= a <= b <= 100000
    else: assert 1 <= v[0] <= 50 and len(v) == v[0] + 1 and all(1 <= a <= 10**9 for a in v[1:])
