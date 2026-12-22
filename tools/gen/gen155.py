"""set155 채점 입력"""
def make(k, size, rng):
    r = rng; s, m = size == "s", size == "m"
    if k == 1:
        n = r.randint(1, 5) if s else r.randint(10, 50) if m else r.randint(90, 100)
        return " ".join(str(r.choice([1, 1000, r.randint(1, 1000), r.randint(1, 1000)])) for _ in range(n)) + " 0\n"
    if k == 2:
        n = r.randint(1, 3) if s else r.randint(4, 10) if m else r.randint(15, 20)
        w = r.randint(1, 3) if s else r.randint(4, 12) if m else r.randint(15, 20)
        lo, hi = r.choice([(-1000, 1000), (-1000, -1), (-5, 5)])
        return f"{n} {w}\n" + "".join(" ".join(str(r.randint(lo, hi)) for _ in range(w)) + "\n" for _ in range(n))
    if k == 3:
        n = r.randint(1, 3) if s else r.randint(4, 12) if m else r.randint(20, 30)
        w = r.randint(1, 3) if s else r.randint(4, 12) if m else r.randint(20, 30)
        q = r.randint(1, 5) if s else r.randint(10, 60) if m else r.randint(200, 350)
        return f"{n} {w} {q}\n" + "".join(f"{r.randrange(n)} {r.randrange(w)}\n" for _ in range(q))
    if k == 4:
        n = r.randint(1, 6) if s else r.randint(10, 80) if m else r.randint(350, 450)
        odd = r.random() < .1
        a = [r.randint(-1000, 1000) for _ in range(n)]
        if odd: a = [x if x % 2 else x - 1 if x > -1000 else x + 1 for x in a]
        return f"{n}\n" + " ".join(map(str, a)) + "\n"
    if k == 5:
        n = r.randint(1, 6) if s else r.randint(10, 60) if m else r.randint(220, 260)
        ids = r.sample(range(1, 10001), n)
        q = r.choice([0, n, r.randint(0, n), r.randint(0, n), n // 2]) if not (size == "l") else r.randint(0, n // 2)
        d = r.sample(ids, q)
        return f"{n} {q}\n" + " ".join(map(str, ids)) + "\n" + (" ".join(map(str, d)) + "\n" if q else "")
    n = r.randint(1, 4) if s else r.randint(5, 15) if m else r.randint(30, 50)
    w = r.randint(1, 4) if s else r.randint(5, 15) if m else r.randint(30, 50)
    q = r.randint(1, 3) if s else r.randint(3, 25) if m else r.randint(150, 200)
    far = 3 if s else r.choice([2, 8, 50]) if m else r.choice([1, 5, 15, 50])
    return f"{n} {w} {q}\n" + "".join(f"{r.randint(1, n)} {r.randint(1, w)} {r.randint(0, far)}\n" for _ in range(q))
def check(k, x):
    v = list(map(int, x.split()))
    if k == 1: assert v[-1] == 0 and 1 <= len(v) - 1 <= 100 and all(1 <= a <= 1000 for a in v[:-1])
    elif k == 2: n, m = v[:2]; assert 1 <= n <= 50 and 1 <= m <= 50 and len(v) == 2 + n * m and all(abs(a) <= 1000 for a in v[2:])
    elif k == 3:
        n, m, q = v[:3]; assert 1 <= n <= 50 and 1 <= m <= 50 and 1 <= q <= 500 and len(v) == 3 + 2 * q
        assert all(0 <= a < n for a in v[3::2]) and all(0 <= a < m for a in v[4::2])
    elif k == 4: assert 1 <= v[0] <= 1000 and len(v) == v[0] + 1 and all(abs(a) <= 1000 for a in v[1:])
    elif k == 5:
        n, q = v[:2]; ids, d = v[2:2 + n], v[2 + n:]
        assert 1 <= n <= 1000 and 0 <= q <= n and len(ids) == n and len(d) == q
        assert len(set(ids)) == n and len(set(d)) == q and set(d) <= set(ids) and all(1 <= a <= 10000 for a in ids)
    else:
        n, m, q = v[:3]; assert 1 <= n <= 50 and 1 <= m <= 50 and 1 <= q <= 200 and len(v) == 3 + 3 * q
        for i in range(q):
            a, b, d = v[3 + 3 * i:6 + 3 * i]; assert 1 <= a <= n and 1 <= b <= m and 0 <= d <= 50
