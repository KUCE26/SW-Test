"""set153 채점 입력"""
def make(k, size, rng):
    r = rng; s, m = size == "s", size == "m"
    if k == 1:
        n = r.randint(1, 5) if s else r.randint(10, 40) if m else r.randint(80, 100)
        pool = r.choice(["tcs", "tcsabq", "abcdefghijklmnopqrstuvwxyz"])
        return f"{n}\n" + " ".join(r.choice(pool) for _ in range(n)) + "\n"
    if k == 2:
        hi = 10 if s else 1000 if m else 10000
        return " ".join(str(r.choice([0, hi, r.randint(0, hi)])) for _ in range(5)) + "\n"
    if k == 3:
        n = r.randint(1, 6) if s else r.randint(10, 80) if m else r.randint(300, 450)
        a = [r.randint(-1000, 1000) or 1 for _ in range(n)]
        if r.random() < .6: a[r.randrange(n)] = 0
        return " ".join(map(str, a)) + "\n"
    if k == 4:
        if s: a = r.randint(1, 30); b = a + r.randint(0, 10)
        elif m: a = r.randint(1, 3000); b = a + r.randint(10, 500)
        else: a = r.randint(1, 2000); b = r.randint(8000, 10000)
        return f"{a} {b}\n"
    if k == 5:
        n = r.randint(2, 6) if s else r.randint(10, 40) if m else 100
        hi = 5 if s else 100 if m else 1000
        a = [r.randint(-hi, hi) for _ in range(n)]
        if r.random() < .75:
            i, j = sorted(r.sample(range(n), 2))
            if not s and r.random() < .5: i, j = n - 2, n - 1
            S = a[i] + a[j]
        else: S = r.choice([2000, -2000, r.randint(-2 * hi, 2 * hi)])
        return f"{n} {S}\n" + " ".join(map(str, a)) + "\n"
    H = r.randint(1, 4) if s else r.randint(3, 15) if m else r.randint(30, 50)
    W = r.randint(1, 4) if s else r.randint(3, 15) if m else r.randint(30, 50)
    n = r.randint(1, 10) if s else r.randint(20, 200) if m else r.randint(700, 1000)
    pool = r.choice(["UDLR", "RRDDUL", "DDRRLU", "UULLDR"])
    a = [r.choice(pool) for _ in range(n)]
    if r.random() < .4: a[r.randrange(n // 2, n)] = "X"
    return f"{H} {W} {n}\n" + " ".join(a) + "\n"
def check(k, x):
    t = x.split()
    if k == 1:
        n = int(t[0]); assert 1 <= n <= 100 and len(t) == n + 1 and all(len(c) == 1 and "a" <= c <= "z" for c in t[1:]); return
    if k == 6:
        H, W, n = map(int, t[:3]); assert 1 <= H <= 50 and 1 <= W <= 50 and 1 <= n <= 1000 and len(t) == n + 3 and set(t[3:]) <= set("UDLRX"); return
    v = list(map(int, t))
    if k == 2: assert len(v) == 5 and all(0 <= a <= 10000 for a in v)
    elif k == 3: assert 1 <= len(v) <= 1000 and all(abs(a) <= 1000 for a in v)
    elif k == 4: a, b = v; assert 1 <= a <= b <= 10000
    else:
        n, S = v[:2]; assert 2 <= n <= 100 and abs(S) <= 2000 and len(v) == n + 2 and all(abs(a) <= 1000 for a in v[2:])
