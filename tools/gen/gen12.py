from common import *
import string

L = string.ascii_letters

def word(rng, al, a=1, b=10):
    return "".join(rng.choice(al) for _ in range(rng.randint(a, b)))

def make(k, size, rng):
    if k == 1:
        n = inr(pick(size, rng, (1, 6), (7, 50), (180, 210)), 1, 100000)
        v = rng.choice([10, 1000, 10 ** 9, 10 ** 9])
        a = inr(ints(rng, n, -v, v), -10 ** 9, 10 ** 9)
        return ln(n) + ln(a)
    if k == 2:
        n = pick(size, rng, (1, 10), (11, 50), (90, 100))
        words = [word(rng, rng.choice([L, "ab", "abcdefg"]), 1, rng.choice([1, 5, 10]))]
        while len(" ".join(words)) < n:
            words.append(word(rng, L, 1, 8))
        s = " ".join(words)[:n].rstrip()
        assert 1 <= len(s) <= 100 and s[0] != " " and "  " not in s
        return s + "\n"
    if k == 3:
        n = inr(pick(size, rng, (1, 7), (8, 60), (350, 450)), 1, 1000)
        v = rng.choice([3, 100, 1000 if n < 400 else 500])
        a = inr(ints(rng, n, -v, v), -1000, 1000)
        return ln(n) + ln(a)
    if k == 4:
        n = inr(pick(size, rng, (1, 6), (7, 30), (80, 100)), 1, 100)
        al = rng.choice([L, "aAbB", "abc"])
        names = set()
        while len(names) < n:
            names.add(word(rng, al if n < 10 else L, 1, 10))
        names = sorted(names); rng.shuffle(names)
        sc = inr(ints(rng, n, 0, 100), 0, 100)
        return ln(n) + rows(zip(names, sc))
    if k == 5:
        n = inr(pick(size, rng, (1, 8), (9, 60), (250, 350)), 1, 1000)
        low = string.ascii_lowercase
        pool = [word(rng, rng.choice([low, "ab"]), 1, rng.choice([2, 5, 10])) for _ in range(rng.choice([1, 3, 10, 60]))]
        w = [rng.choice(pool) for _ in range(n)]
        s, i = ln(n), 0
        while i < n:
            step = rng.randint(1, n) if rng.random() < .3 else n
            s += ln(w[i:i + step]); i += step
        while len(s) > LIMIT:
            return make(k, size, rng)
        return s
    if k == 6:
        n = pick(size, rng, (1, 8), (9, 60), (600, 1000))
        stack, s = [], ""
        pr = {"(": ")", "[": "]", "{": "}"}
        while len(s) + len(stack) < n - 1:
            if stack and rng.random() < .48: s += pr[stack.pop()]
            else:
                c = rng.choice("([{"); stack.append(c); s += c
        s += "".join(pr[c] for c in reversed(stack))
        if not s: s = "()"
        mode = rng.choice(["ok", "ok", "ok", "type", "del", "add"])
        if mode != "ok":
            i = rng.randrange(len(s))
            if mode == "type": s = s[:i] + rng.choice([c for c in "()[]{}" if c != s[i]]) + s[i + 1:]
            elif mode == "del" and len(s) > 1: s = s[:i] + s[i + 1:]
            else: s = s[:i] + rng.choice("()[]{}") + s[i:]
        inr(len(s), 1, 1000)
        return s + "\n"
    if k == 7:
        n, m = [inr(pick(size, rng, (1, 4), (5, 12), (15, 20)), 1, 20) for _ in range(2)]
        p = rng.choice([0, .1, .2, .3, .4])
        g = [[1 if rng.random() < p else 0 for _ in range(m)] for _ in range(n)]
        g[0][0] = g[n - 1][m - 1] = 0
        return ln(n, m) + rows(g)
    if k == 8:
        n = inr(pick(size, rng, (1, 3), (4, 7), (8, 10)), 1, 10)
        g = mat(rng, n, n, -100, 100)
        inr(g, -100, 100)
        return ln(n) + rows(g)

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(12, make)
