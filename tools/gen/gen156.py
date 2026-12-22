import random, re, string
AZ = string.ascii_lowercase
def word(rng, a, b, al=AZ): return "".join(rng.choice(al) for _ in range(rng.randint(a, b)))
def span(size, rng, hi): return {"s": (1, max(1, hi // 20)), "m": (hi // 20 + 1, hi // 3), "l": (hi * 9 // 10, hi)}[size]

def make(k, size, rng):
    if k == 1: return word(rng, *span(size, rng, 30)) + "\n"
    if k == 2:
        s = word(rng, *span(size, rng, 100), rng.choice([AZ, "keya", "key"]))
        if rng.random() < .7:
            p = rng.choice([0, len(s), rng.randint(0, len(s))]); s = (s[:p] + "key" + s[p:])[:100]
        return s + "\n"
    if k == 3: return word(rng, *span(size, rng, 1000), rng.choice(["0123456789", "01", "89"])) + "\n"
    if k == 4:
        al = rng.choice([AZ + AZ.upper() + "0123456789    ", AZ.upper() + " ", AZ + "   ", "0123456789 a"])
        a, b = span(size, rng, 100)
        s = word(rng, a, b, al).strip()
        return (s or "Z") + "\n"
    if k == 5: return word(rng, *span(size, rng, 1000), rng.choice([AZ, "ab", "xyz", AZ[-6:]])) + "\n"
    if k == 6:
        n, m = [rng.randint(*{"s": (1, 4), "m": (5, 10), "l": (17, 20)}[size]) for _ in range(2)]
        al = rng.choice(["ab", "abc", "a"] if size != "l" else ["ab", "abc"])
        w = word(rng, 1, rng.choice([2, 3, 4]) if rng.random() < .9 else 20, al)
        return f"{n} {m}\n" + "".join(word(rng, m, m, al) + "\n" for _ in range(n)) + w + "\n"

def check(k, x):
    L = x.split("\n"); assert L[-1] == ""; L = L[:-1]
    if k < 6:
        assert len(L) == 1; s = L[0]
        pat = {1: r"[a-z]{1,30}", 2: r"[a-z]{1,100}", 3: r"[0-9]{1,1000}", 4: r"(?=.{1,100}$)[A-Za-z0-9]([A-Za-z0-9 ]*[A-Za-z0-9])?", 5: r"[a-z]{1,1000}"}[k]
        assert re.fullmatch(pat, s), (k, s)
    else:
        n, m = map(int, L[0].split()); assert 1 <= n <= 20 and 1 <= m <= 20 and len(L) == n + 2
        assert all(re.fullmatch(r"[a-z]{%d}" % m, r) for r in L[1:n + 1]) and re.fullmatch(r"[a-z]{1,20}", L[-1])

def ref(k, x):
    L = x.split("\n")[:-1]
    if k == 4:
        s = L[0]; return [s.swapcase(), str(sum(c.isalpha() for c in s))]
    if k == 5:
        s = L[0]; c = min(set(s), key=lambda c: (-s.count(c), c)); return [f"{c} {s.count(c)}"]
    n, m = map(int, L[0].split()); g, w = L[1:n + 1], L[-1]; q = len(w)
    h = sum(g[r][c:c + q] == w for r in range(n) for c in range(m))
    v = sum("".join(g[r + i][c] for i in range(q) if r + i < n) == w for r in range(n) for c in range(m))
    return [f"{h} {v}"]
