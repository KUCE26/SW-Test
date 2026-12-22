"""만들어진 입력 문자열을 처음부터 다시 읽어 지문의 범위·조건을 assert 로 확인한다."""
import re

class T:
    def __init__(s, text):
        assert text.endswith("\n")  # 길이 2,500 이하는 grow.py 가 거른다
        s.t, s.i = text.split(), 0
    def w(s):
        s.i += 1
        return s.t[s.i - 1]
    def n(s, a, b):
        x = int(s.w()); assert a <= x <= b, (x, a, b); return x
    def v(s, c, a, b):
        return [s.n(a, b) for _ in range(c)]
    def g(s, r, c, a, b):
        return [s.v(c, a, b) for _ in range(r)]
    def s_(s, r, c, al):
        g = [s.w() for _ in range(r)]
        assert all(len(x) == c and set(x) <= set(al) for x in g), g
        return g
    def end(s):
        assert s.i == len(s.t), ("남은 토큰", s.t[s.i:s.i + 5])

def uniq(x):
    assert len(set(x)) == len(x), "중복"

def edges(x, undirected=True, unique=True):
    assert all(a != b for a, b in x)
    if unique:
        uniq([frozenset(e) if undirected else tuple(e) for e in x])

def reach_root(n, par):
    for i in range(1, n + 1):
        x, c = i, 0
        while x != 1:
            x = par[x]; c += 1; assert c <= n, "순환"

def cnt(g, ch):
    return sum(r.count(ch) for r in g)

def v101(k, t, s):
    if k == 1: n, m = t.v(2, 1, 20); t.g(n, m, -100, 100)
    if k == 2: n, m = t.v(2, 1, 20); t.g(n, m, 0, 100); t.n(0, n - 1); t.n(0, m - 1)
    if k == 3: n, m = t.v(2, 1, 50); t.g(n, m, -100, 100)
    if k == 4: n = t.n(1, 50); t.g(n, n, -100, 100)
    if k == 5: n, K = t.v(2, 1, 30); assert K <= n; t.g(n, n, -100, 100)
    if k == 6: t.v(2, 1, 20); t.n(1, 400)
    if k == 7:
        n, m = t.v(2, 1, 100); q = t.n(1, 100000); t.g(n, m, -100, 100)
        for _ in range(q): t.n(1, n); t.n(1, m); t.n(1, n); t.n(1, m)
    if k == 8: h, w = t.v(2, 1, 4); t.g(h * w, h * w, 1, h * w)
    if k == 9:
        n, m = t.v(2, 1, 10); q = t.n(1, 30); t.g(n, m, 0, 99)
        for _ in range(q):
            c = t.w(); assert c in list("HVTRC")
            if c == "T": n, m = m, n
            if c in "RC": t.n(1, n if c == "R" else m); t.n(0, 100)
    if k == 10: n = t.n(3, 20); t.n(1, 10); t.n(0, 50); t.g(n, n, -9, 9)

def v102(k, t, s):
    if k == 1: n = t.n(2, 100); t.n(-200, 200); t.v(n, -100, 100)
    if k == 2: n = t.n(1, 15); t.n(1, 1000); t.v(n, 1, 100)
    if k == 3: n = t.n(3, 50); t.n(0, 3000); t.v(n, 1, 1000)
    if k == 4: n = t.n(1, 15); t.v(2, 0, 1500); t.g(n, 2, 1, 100)
    if k == 5:
        n = t.n(1, 8); t.v(n, 0, 100); g = t.g(n, n, 0, 100)
        assert all(g[i][i] == 0 for i in range(n))
    if k == 6:
        n = t.n(2, 16); assert n % 2 == 0; m = t.n(0, 40); t.v(n, 1, 1000); edges(t.g(m, 2, 1, n), unique=False)
    if k == 7:
        p = t.w(); assert re.fullmatch(r"[1-9?][0-9?]{0,5}", p); t.n(1, 1000)
    if k == 8: n, m = t.v(2, 1, 15); t.n(0, 225); t.s_(n, m, ".#")
    if k == 9:
        n, m = t.v(2, 1, 10); K = t.n(1, 4); t.n(1, 10); g = t.s_(n, m, ".#o")
        assert K <= cnt(g, "o") <= 12
    if k == 10: n = t.n(1, 10); m = t.n(1, 20); t.v(2, 0, 100); t.g(n, m, -9, 9)

def v103(k, t, s):
    if k == 1: assert re.fullmatch(r"[RF]{1,100}", t.w())
    if k == 2: n, m = t.v(2, 1, 100); t.n(0, n - 1); t.n(0, m - 1); t.n(0, 3); t.n(0, 1000)
    if k == 3:
        n, m = t.v(2, 1, 20); g = t.s_(n, m, ".#"); r = t.n(1, n); c = t.n(1, m)
        assert g[r - 1][c - 1] == "."; assert re.fullmatch(r"[UDLR]{1,200}", t.w())
    if k == 4: t.n(1, 20); t.n(1, 1000); t.n(1, 10 ** 9); t.n(1, 1000)
    if k == 5: n, m = t.v(2, 1, 20); t.s_(n, m, ".#ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    if k == 6:
        n = t.n(2, 20); K = t.n(1, 50); assert K <= n * n; t.n(1, 100); pos = []
        for _ in range(K): pos.append((t.n(1, n), t.n(1, n))); t.n(1, 100); t.n(0, 3)
        uniq(pos)
    if k == 7: t.v(2, 1, 20); t.n(1, 100); assert re.fullmatch(r"[SLR]{1,400}", t.w())
    if k == 8:
        n = t.n(1, 10); q = t.n(1, 20); t.g(n, n, 0, 999)
        for _ in range(q):
            r, c = t.v(2, 1, n); L = t.n(1, n); assert r + L - 1 <= n and c + L - 1 <= n; assert t.w() in ("1", "-1")
    if k == 9:
        n, m = t.v(2, 1, 10); t.n(1, 100); t.n(4, 100); t.v(2, 0, 100); P = t.n(0, 5); g = t.g(n, m, -1, 1000)
        p = [(t.n(1, n), t.n(1, m)) for _ in range(P)]; uniq(p); assert all(g[r - 1][c - 1] != -1 for r, c in p)
    if k == 10:
        n = t.n(2, 15); t.n(1, 200); g = t.s_(n, n, ".#*^>v<"); r, c = t.v(2, 1, n); t.n(0, 3); assert g[r - 1][c - 1] == "."

def v104(k, t, s):
    if k == 1: n = t.n(1, 100); t.v(n, 1, 1000)
    if k == 2: n = t.n(1, 100); t.n(0, 1000); uniq(t.v(n, 1, 1000))
    if k == 3: assert re.fullmatch(r"[a-z]{1,100000}", t.w())
    if k == 4:
        for _ in range(t.n(1, 1000)):
            c = t.w(); assert c in ("W", "D", "U")
            if c == "W": assert re.fullmatch("[a-z]", t.w())
    if k in (5, 7):
        ids = []
        for _ in range(t.n(1, 1000)):
            c = t.w()
            if k == 5:
                assert c in ("A", "B", "S")
                if c != "S": ids.append(t.n(1, 1000))
            else:
                assert c in ("C", "S", "G")
                if c == "C": ids.append(t.n(1, 1000)); t.n(1, 5)
                if c == "G": t.n(1, 5)
        uniq(ids)
    if k == 6:
        for _ in range(t.n(1, 500)):
            x = t.w(); assert x in ("+", "-", "*", "/") or 0 <= int(x) <= 1000
    if k == 8: n = t.n(1, 100000); t.v(n, 1, 1000000)
    if k == 9: n = t.n(1, 100000); t.n(0, 10 ** 6); t.v(n, 0, 10 ** 6)
    if k == 10:
        e = t.w(); assert 1 <= len(e) <= 200 and re.fullmatch(r"[0-9+\-*/()\[\]{}]+", e)
        assert all(int(x) <= 1000 for x in re.findall(r"\d+", e))
        # 괄호를 빼면 올바른 식, 빈 괄호·생략 곱 없음
        assert re.fullmatch(r"\d+([+\-*/]\d+)*", re.sub(r"[()\[\]{}]", "", e))
        assert not re.search(r"[(\[{][+\-*/)\]}]|[+\-*/][)\]}]|[)\]}][(\[{0-9]|[0-9][(\[{]", e)

def v105(k, t, s):
    if k in (1, 7):
        n = t.n(1, 100); m = t.n(0, 1000 if k == 1 else 200); edges(t.g(m, 2, 1, n))
    if k == 2:
        n, m = t.v(2, 1, 30); g = t.g(n, m, 1, 9); r = t.n(1, n); c = t.n(1, m); assert t.n(1, 9) != g[r - 1][c - 1]
    if k == 3:
        n = t.n(1, 100); m = t.n(0, 1000); edges(t.g(m, 2, 1, n), undirected=False); t.n(1, n); K = t.n(1, 100); t.v(K, 1, n)
    if k == 4: n, m = t.v(2, 1, 50); t.g(n, m, 0, 1)
    if k in (5, 8): n, m = t.v(2, 1, 50); t.s_(n, m, ".#")
    if k == 6:
        n, m = t.v(2, 1, 5); assert n * m >= 2; g = t.g(n, m, 0, 2); assert g[0][0] == 0 == g[-1][-1]
    if k == 9: n, m = t.v(2, 1, 50); t.n(1, 10000); t.g(n, m, 1, 10000)
    if k == 10: n = t.n(1, 30); t.g(n, n, 0, 2)

def v106(k, t, s):
    if k == 1:
        n, m = t.v(2, 1, 30); g = t.g(n, m, 0, 1); r = t.n(1, n); c = t.n(1, m); assert g[0][0] == 0 == g[r - 1][c - 1]
    if k in (2, 3):
        n = t.n(1, 100); m = t.n(0, 500)
        if k == 2: t.n(1, n)
        edges(t.g(m, 2, 1, n))
    if k == 4:
        n = t.n(2, 30); g = t.s_(n, n, ".#")
        for _ in range(2): r, c = t.v(2, 1, n); assert g[r - 1][c - 1] == "."
    if k == 5: S, T_, L = int(t.w()), int(t.w()), t.n(1, 100000); assert 0 <= S <= L and 0 <= T_ <= L
    if k == 6: n, m = t.v(2, 1, 50); t.s_(n, m, ".#AB")
    if k in (7, 8, 9, 10):
        n, m = t.v(2, 1, 30); assert n * m >= (3 if k == 10 else 2)
        if k == 9: t.n(0, 5)
        if k == 10: t.n(1, 5)
        g = t.s_(n, m, {7: ".#SE", 8: ".#SE123456789", 9: ".#CSE", 10: ".#SPE*"}[k])
        assert cnt(g, "S") == 1
        if k == 10: assert cnt(g, "P") == 1 and cnt(g, "E") >= 1
        else: assert cnt(g, "E") == 1
        if k == 8: assert all(cnt(g, d) in (0, 2) for d in "123456789")

def v107(k, t, s):
    if k == 1: t.n(1, 6)
    if k == 2: n = t.n(1, 20); t.n(1, 1000); t.v(n, 1, 100)
    if k == 3: t.n(1, 4); t.n(1, 5)
    if k == 4: n, K = t.v(2, 1, 10); assert K <= n; uniq(t.v(n, 1, 100))
    if k == 5: n = t.n(1, 20); t.n(1, 2000); t.v(n, 1, 100)
    if k == 6: n = t.n(1, 10); t.g(n, n, 0, 1)
    if k == 7: n = t.n(2, 9); t.n(0, n - 1); t.v(n, 0, 9)
    if k == 8: n = t.n(1, 10); assert all(x != 0 for r in t.g(n, n, -1, 100) for x in r)
    if k == 9:
        n = t.n(1, 10); M, S = t.v(2, 0, 45); F = t.n(0, n); edges(t.g(M, 2, 1, n), unique=False); edges(t.g(S, 2, 1, n), unique=False)
        uniq([(t.n(1, n), t.n(1, n))[0] for _ in range(F)])
    if k == 10: h, w = t.v(2, 1, 5); t.n(0, 2); t.g(h, w, 0, 1)

def v108(k, t, s):
    if k == 1: t.n(1, 30)
    if k == 2: n = t.n(1, 1000); t.v(n, -100, 100)
    if k == 3: n = t.n(1, 10000); t.v(n, 0, 1000)
    if k == 4: n = t.n(1, 100000); t.v(n, -1000, 1000)
    if k == 5: n, m = t.v(2, 1, 100); t.g(n, m, 0, 9)
    if k == 6: n = t.n(1, 100); t.n(1, 1000); t.g(n, 2, 1, 1000)
    if k == 7: n = t.n(1, 1000); t.n(1, 10000); t.v(n, 1, 10000)
    if k == 8:
        for _ in range(2): assert re.fullmatch(r"[a-z]{1,1000}", t.w())
    if k == 9: n = t.n(1, 100); t.v(n, 1, 1000)
    if k == 10:
        n = t.n(2, 12); M = t.n(0, 20); g = t.g(n, n, 0, 1000); assert all(g[i][i] == 0 for i in range(n)); edges(t.g(M, 2, 2, n), unique=False)

def v109(k, t, s):
    if k == 1:
        n = t.n(1, 1000); ids = []
        for _ in range(n): ids.append(t.n(1, 10 ** 6)); t.n(0, 1000)
        uniq(ids)
    if k == 2: t.n(0, 10 ** 9)
    if k == 3:
        for a, b in t.g(t.n(1, 100000), 2, 0, 10 ** 9): assert a < b
    if k == 4: n = t.n(1, 100000); t.g(2, n, 1, 10 ** 9)
    if k == 5: n = t.n(1, 10000); t.v(n, 1, 1000)
    if k == 6:
        for _ in range(t.n(1, 100)):
            x = t.w(); assert re.fullmatch(r"0|[1-9]\d*", x) and int(x) <= 10 ** 9
    if k == 7:
        n = t.n(1, 100000); t.n(1, 10 ** 9)
        for a, b in t.g(n, 2, 0, 10 ** 9): assert a < b
    if k == 8: A, B = t.v(2, 1, 100000); W = t.n(1, 10 ** 9); t.v(A + B, 1, W)
    if k == 9:
        n, D = t.v(2, 1, 1000); t.n(1, 10); B = t.n(0, D)
        if B: uniq(t.v(B, 1, D))
        else: t.n(0, 0)
        for _ in range(n): t.n(1, D); t.n(1, 10000)
    if k == 10:
        for _ in range(t.n(1, 1000)): t.v(2, 1, 1000); t.n(0, 1)

def v110(k, t, s):
    if k == 1:
        n = t.n(1, 1000); t.n(1, 100000); a = t.v(n, 1, 100000); uniq(a); assert a == sorted(a)
    if k == 2:
        n, q = t.v(2, 1, 1000); a = t.v(n, 1, 1000); assert a == sorted(a); t.v(q, 1, 1000)
    if k == 3: n, q = t.v(2, 1, 100000); t.v(n + q, -10 ** 9, 10 ** 9)
    if k == 4:
        n, q = t.v(2, 1, 100000); t.v(n, -10 ** 9, 10 ** 9)
        for _ in range(q): L = t.n(1, n); t.n(L, n)
    if k == 5: n = t.n(2, 100000); t.n(-2 * 10 ** 9, 2 * 10 ** 9); t.v(n, -10 ** 9, 10 ** 9)
    if k == 6: n = t.n(1, 100000); t.n(1, 10 ** 14); t.v(n, 1, 10 ** 9)
    if k == 7: n = t.n(1, 100000); t.n(1, 10 ** 14); t.n(1, 10 ** 9); t.v(n, 1, 10 ** 9)
    if k == 8:
        n = t.n(2, 100000); t.n(2, n); P = t.n(0, 10 ** 9); a = t.v(n, 0, 10 ** 9); uniq(a); assert P in a
    if k == 9: n = t.n(1, 100000); t.n(1, n); t.n(0, n); t.v(n, 0, 10 ** 9)
    if k == 10:
        n = t.n(1, 100000); m = t.n(1, 10 ** 9); D = t.n(2, 10 ** 6); t.n(1, (n - n // D) * m)

def v111(k, t, s):
    if k in (1, 4, 6):
        n = t.n(1, 10000 if k == 4 else 1000); q = t.n(1, 1000 if k == 4 else 100)
        par = {i: t.n(1, n) for i in range(2, n + 1)}; reach_root(n, par)
        t.v(q * (2 if k == 6 else 1), 1, n)
    if k == 2:
        n, q = t.v(2, 1, 100000); c = [(t.n(0, 1), t.n(1, n), t.n(1, n))[0] for _ in range(q)]; assert 1 in c
    if k == 3:
        n = t.n(1, 100); g = t.g(n, 2, 0, n); par = {}
        for i, r in enumerate(g, 1):
            for c in r:
                if c: assert c != 1 and c not in par; par[c] = i
        assert len(par) == n - 1; reach_root(n, par)
    if k == 5: n = t.n(1, 100000); m = t.n(0, 100000); t.g(m, 2, 1, n)
    if k == 7:
        n = t.n(1, 10000); p = {i: i for i in range(1, n + 1)}
        def f(x):
            while p[x] != x: x = p[x]
            return x
        for _ in range(n - 1):
            a, b = t.v(2, 1, n); t.n(1, 10 ** 9); assert f(a) != f(b); p[f(a)] = f(b)
    if k == 8:
        n, q = t.v(2, 1, 100000); t.n(1, n); t.v(n, 0, 10 ** 9); c = []
        for _ in range(q):
            x = t.n(1, 2); c.append(x); t.v(2 if x == 1 else 1, 1, n)
        assert 2 in c
    if k == 9:
        n = t.n(1, 1000); m = t.n(0, 100000); K = t.n(0, 1000); t.v(n, -1, 10 ** 9)
        for _ in range(m): a, b = t.v(2, 1, n); assert a != b; t.n(1, 10 ** 9)
        edges(t.g(K, 2, 1, n), unique=False)
    if k == 10:
        n = t.n(2, 100000); m = t.n(1, 100000); K = t.n(1, m); edges(t.g(m, 2, 1, n), unique=False); uniq(t.v(K, 1, m))

def v112(k, t, s):
    if k == 1:
        c = []
        for _ in range(t.n(1, 100000)):
            x = t.n(1, 2); c.append(x)
            if x == 1: t.n(1, 10 ** 9)
        assert 2 in c
    if k == 2: n = t.n(1, 1000); m = t.n(0, 10000); edges(t.g(m, 2, 1, n), undirected=False)
    if k == 3: n, K = t.v(2, 1, 100000); assert K <= n; t.v(n, 1, 10 ** 9)
    if k == 4: n = t.n(1, 100000); t.v(n, 1, 10 ** 9)
    if k == 5: n = t.n(1, 100000); m = t.n(0, 100000); edges(t.g(m, 2, 1, n), unique=False)
    if k == 6:
        n = t.n(2, 10000); m = t.n(0, 100000); S, E = t.v(2, 1, n); assert S != E
        for _ in range(m): a, b = t.v(2, 1, n); assert a != b; t.n(1, 10 ** 9)
    if k == 7: n, m = t.v(2, 1, 100); t.g(n, m, 0, 1000)
    if k == 8:
        n = t.n(1, 100); m = t.n(0, 10000); F = t.n(1, 100)
        for _ in range(m): a, b = t.v(2, 1, n); assert a != b; t.n(1, 10 ** 9)
        t.v(F, 1, n)
    if k == 9:
        n = t.n(1, 100000); m = t.n(0, 100000)
        for _ in range(n): t.n(0, 10 ** 9); t.n(1, 10 ** 9)
        for _ in range(m): a, b = t.v(2, 1, n); assert a != b; t.n(0, 10 ** 9)
    if k == 10:
        n = t.n(2, 10000); m = t.n(0, 100000); K = t.n(0, n); uniq(t.v(K, 1, n))
        for _ in range(m): a, b = t.v(2, 1, n); assert a != b; t.n(1, 10 ** 9)

def v12(k, t, s):
    if k == 1: t.v(t.n(1, 100000), -10 ** 9, 10 ** 9)
    if k == 2:
        assert re.fullmatch(r"[A-Za-z]+( [A-Za-z]+)*\n", s) and 1 <= len(s) - 1 <= 100; t.i = len(t.t)
    if k == 3: t.v(t.n(1, 1000), -1000, 1000)
    if k == 4:
        for _ in range(t.n(1, 100)): assert re.fullmatch("[A-Za-z]{1,10}", t.w()); t.n(0, 100)
    if k == 5:
        for _ in range(t.n(1, 1000)): assert re.fullmatch("[a-z]{1,10}", t.w())
    if k == 6: assert re.fullmatch(r"[()\[\]{}]{1,1000}", t.w())
    if k == 7:
        n, m = t.v(2, 1, 20); g = t.g(n, m, 0, 1); assert g[0][0] == 0 == g[-1][-1]
    if k == 8: n = t.n(1, 10); t.g(n, n, -100, 100)

def verify(setno, k, s):
    t = T(s)
    globals()[f"v{setno}"](k, t, s)
    t.end()

def checked(setno, make):
    def f(k, size, rng):
        s = make(k, size, rng)
        verify(setno, k, s)
        return s
    return f
