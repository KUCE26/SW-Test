"""set151 채점 입력: make(k, size, rng) 와 범위 · 형식 검사 check(k, inp)"""
import re
AZ = "abcdefghijklmnopqrstuvwxyz"
def word(r, a, b): return "".join(r.choice(AZ) for _ in range(r.randint(a, b)))
def name(r): return word(r, 1, 8).capitalize()
def make(k, size, rng):
    r = rng; big = size == "l"
    if k == 1:
        h = r.choice([0, 23, r.randint(0, 23)]); m = r.choice([0, 59, r.randint(0, 59)])
        return f"{word(r, 1, 20 if big else 8).capitalize()}\n{h} {m}\n"
    if k == 2:
        def v():
            if size == "s": return str(r.randint(0, 9))
            if size == "m": return f"{r.randint(0, 9999) / 10}"
            return str(r.choice([1000, 999.5, r.randint(900, 1000), r.randint(0, 100000) / 100]))
        return f"{v()} {v()} {v()}\n"
    if k == 3:
        n = r.randint(1, 6) if size == "s" else r.randint(20, 100) if size == "m" else r.randint(400, 600)
        hi = r.choice([10, 1000])
        a = [str(r.randint(0, hi)) for _ in range(n)]
        return "".join(x + (r.choice("  \n") if i < n - 1 else "\n") for i, x in enumerate(a))
    if k == 4:
        t = r.randint(1, 3) if size == "s" else r.randint(5, 30) if size == "m" else r.randint(90, 100)
        hi = 10 if size == "s" else 1000000
        return f"{t}\n" + "".join(f"{r.randint(-hi, hi)} {r.randint(-hi, hi)}\n" for _ in range(t))
    if k == 5:
        n = r.randint(1, 3) if size == "s" else r.randint(4, 10) if size == "m" else 20
        def line():
            s = " ".join(word(r, 1, 7) for _ in range(r.randint(1, 4 if not big else 12)))
            return s[:60].strip()
        return f"{n}\n" + "".join(line() + "\n" for _ in range(n))
    n = r.randint(1, 3) if size == "s" else r.randint(4, 9) if size == "m" else 20
    m = r.randint(1, 2) if size == "s" else r.randint(2, 5) if size == "m" else 10
    out = f"{n} {m}\n"
    for _ in range(n):
        nm = " ".join(name(r) for _ in range(r.randint(1, 3)))[:30].strip()
        lo = r.choice([0, 0, 90])
        out += nm + "\n" + " ".join(str(r.randint(lo, 100)) for _ in range(m)) + "\n"
    return out
def check(k, x):
    L = x.rstrip("\n").split("\n"); t = x.split()
    if k == 1:
        assert re.fullmatch(r"[A-Za-z]{1,20}", L[0]) and len(L) == 2
        h, m = map(int, L[1].split()); assert 0 <= h <= 23 and 0 <= m <= 59
    elif k == 2: assert len(t) == 3 and all(0 <= float(v) <= 1000 for v in t)
    elif k == 3: assert 1 <= len(t) <= 1000 and all(0 <= int(v) <= 1000 for v in t)
    elif k == 4:
        n = int(L[0]); assert 1 <= n <= 100 and len(L) == n + 1
        for l in L[1:]:
            a, b = map(int, l.split()); assert abs(a) <= 10**6 and abs(b) <= 10**6
    elif k == 5:
        n = int(L[0]); assert 1 <= n <= 20 and len(L) == n + 1
        assert all(1 <= len(l) <= 60 and re.fullmatch(r"[a-z]([a-z ]*[a-z])?", l) for l in L[1:])
    else:
        n, m = map(int, L[0].split()); assert 1 <= n <= 20 and 1 <= m <= 10 and len(L) == 2 * n + 1
        for i in range(n):
            nm = L[1 + 2 * i]; assert len(nm) <= 30 and re.fullmatch(r"[A-Za-z]([A-Za-z ]*[A-Za-z])?", nm)
            s = L[2 + 2 * i].split(); assert len(s) == m and all(0 <= int(v) <= 100 for v in s)
