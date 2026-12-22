from common import *

AL = "abcdefghijklmnopqrstuvwxyz"

def make(k, size, rng):
    if k == 1:
        n = inr(pick(size, rng, (1, 5), (6, 30), (70, 100)), 1, 100)
        return ln(n) + ln(inr(ints(rng, n, 1, 1000), 1, 1000))
    if k == 2:
        n = inr(pick(size, rng, (1, 5), (6, 30), (70, 100)), 1, 100)
        K = inr(rng.choice([0, 1, n, n - 1, n + 1, rng.randint(0, 1000), 1000]), 0, 1000)
        return ln(n, K) + ln(inr(rng.sample(range(1, 1001), n), 1, 1000))
    if k == 3:
        L = pick(size, rng, (1, 8), (9, 60), (500, 2400))
        al = rng.choice(["ab", "abc", "abcde", AL])
        mode = rng.choice(["rand", "empty", "rest", "rest"])
        if mode == "rand":
            s = "".join(rng.choice(al) for _ in range(L))
        else:
            st = ""
            for _ in range(max(1, L // 2)):
                p = rng.randint(0, len(st))
                c = rng.choice(al)
                st = st[:p] + c + c + st[p:]
            if mode == "rest":
                for _ in range(rng.randint(1, 4)):
                    p = rng.randint(0, len(st))
                    st = st[:p] + rng.choice(al) + st[p:]
            s = st
        inr(len(s), 1, 100000)
        return s + "\n"
    if k == 4:
        n = inr(pick(size, rng, (1, 7), (8, 40), (250, 500)), 1, 1000)
        w = rng.choice([(6, 2, 2), (4, 3, 3), (3, 1, 5), (2, 5, 3)])
        al = rng.choice(["ab", AL])
        s = ln(n)
        for _ in range(n):
            t = rng.choices("WDU", w)[0]
            s += ("W " + rng.choice(al) if t == "W" else t) + "\n"
        return s
    if k == 5:
        n = inr(pick(size, rng, (1, 7), (8, 40), (200, 350)), 1, 1000)
        ids = rng.sample(range(1, 1001), n)
        w = rng.choice([(3, 3, 3), (5, 1, 4), (1, 5, 4), (2, 2, 5), (1, 0, 2), (0, 1, 2), (0, 0, 1)] if size == "s" else [(3, 3, 3), (5, 1, 4), (1, 5, 4), (2, 2, 5), (4, 4, 1)])
        s = ln(n)
        for i in range(n):
            t = rng.choices("ABS", w)[0]
            s += ("S" if t == "S" else f"{t} {ids[i]}") + "\n"
        return s
    if k == 6:
        n = pick(size, rng, (1, 7), (8, 40), (150, 500))
        mode = rng.choice(["ok", "ok", "ok", "few", "many", "zero"])
        while True:
            toks, st, bad = [], [], False
            target = n
            while len(toks) < target:
                if len(st) >= 2 and (rng.random() < .48 or len(toks) + len(st) >= target):
                    op = rng.choice("+-*/")
                    b, a = st.pop(), st.pop()
                    if op == "/" and b == 0:
                        if mode != "zero": op = "+"
                        else:
                            bad = True
                    v = a + b if op == "+" else a - b if op == "-" else a * b if op == "*" else (0 if b == 0 else int(a / b) if abs(a) < 2 ** 50 else (abs(a) // abs(b)) * (1 if (a < 0) == (b < 0) else -1))
                    if abs(v) > 10 ** 12:
                        op, v = "-", a - b
                    toks.append(op); st.append(v)
                else:
                    v = rng.choice([0, 1, 2, rng.randint(0, 9), rng.randint(0, 1000), 1000])
                    toks.append(v); st.append(v)
            if mode == "few":
                p = rng.randrange(len(toks) + 1); toks.insert(p, rng.choice("+-*/"))
            if mode == "many":
                toks.append(rng.randint(0, 9))
            if len(toks) <= 500 and all(abs(x) <= 10 ** 12 for x in st):
                break
        # 끼워 넣은 뒤에도 중간값이 범위 안인지 확인
        st = []
        for t in toks:
            if isinstance(t, int): inr(t, 0, 1000); st.append(t)
            else:
                if len(st) < 2: break
                b, a = st.pop(), st.pop()
                if t == "/" and b == 0: break
                v = a + b if t == "+" else a - b if t == "-" else a * b if t == "*" else (abs(a) // abs(b)) * (1 if (a < 0) == (b < 0) else -1)
                if abs(v) > 10 ** 12: return make(k, size, rng)
                st.append(v)
        inr(len(toks), 1, 500)
        return ln(len(toks)) + ln(toks)
    if k == 7:
        n = inr(pick(size, rng, (1, 7), (8, 40), (200, 300)), 1, 1000)
        ids = rng.sample(range(1, 1001), n)
        w = rng.choice([(5, 3, 1), (4, 3, 3), (6, 1, 2), (3, 5, 1), (0, 1, 1) if size == "s" else (5, 4, 2)])
        hi = rng.choice([2, 3, 5, 5])
        s = ln(n)
        for i in range(n):
            t = rng.choices("CSG", w)[0]
            if t == "C": s += ln("C", ids[i], rng.randint(1, hi))
            elif t == "S": s += "S\n"
            else: s += ln("G", rng.choice([5, rng.randint(1, 5)]))
        return s
    if k == 8:
        n = inr(pick(size, rng, (1, 6), (7, 40), (250, 400)), 1, 100000)
        v = rng.choice([2, 5, 100, 1000000 if n < 300 else 9999])
        a = ints(rng, n, 1, v)
        t = rng.random()
        if t < .1: a = sorted(rng.randint(1, v) for _ in range(n))
        elif t < .2: a = sorted((rng.randint(1, v) for _ in range(n)), reverse=True)
        inr(a, 1, 1000000)
        return ln(n) + ln(a)
    if k == 9:
        n = inr(pick(size, rng, (1, 7), (8, 40), (300, 500)), 1, 100000)
        base = rng.choice([1, 100, 999000])
        spread = rng.choice([3, 10, 100])
        a = [base + rng.randint(0, spread) for _ in range(n)]
        if rng.random() < .3:
            x = base
            for i in range(n):
                x = max(1, min(1000000, x + rng.randint(-2, 3))); a[i] = x
        p = rng.choice([0, .05, .2, .5])
        a = [0 if rng.random() < p else x for x in a]
        if rng.random() < .07: a = [0] * n
        D = rng.choice([0, 1, spread // 2, spread, rng.randint(0, spread), 1000000])
        inr(a, 0, 1000000); inr(D, 0, 1000000)
        return ln(n, D) + ln(a)
    if k == 10:
        limit = pick(size, rng, (1, 12), (15, 60), (130, 200))
        mode = rng.choice(["ok", "ok", "ok", "ok", "brk", "zero"])
        hi = rng.choice([9, 9, 100, 1000])
        P = ["()", "[]", "{}"]
        class Big(Exception): pass
        class Zero(Exception): pass
        def ap(a, op, b):
            if op == "+": v = a + b
            elif op == "-": v = a - b
            elif op == "*": v = a * b
            else:
                if b == 0: raise Zero
                v = (abs(a) // abs(b)) * (1 if (a < 0) == (b < 0) else -1)
            if abs(v) > 10 ** 12: raise Big
            return v
        def expr(budget, depth):
            # (문자열, 값)
            terms = []
            def factor(b):
                if b > 4 and depth < 30 and rng.random() < .35:
                    s, v = expr(rng.randint(3, b - 2), depth + 1)
                    p = rng.choice(P)
                    return p[0] + s + p[1], v
                x = rng.choice([0 if mode == "zero" else 1, rng.randint(1, hi), rng.randint(0 if mode == "zero" else 1, hi)])
                return str(x), x
            s, v = factor(budget)
            total, op0, cur = 0, "+", v
            while len(s) < budget - 1:
                op = rng.choice("++--**//")
                t, w = factor(budget - len(s) - 1)
                if len(s) + 1 + len(t) > budget: break
                s += op + t
                if op in "*/":
                    if op == "/" and w == 0 and mode != "zero": raise Zero
                    cur = ap(cur, op, w)
                else:
                    total = ap(total, op0, cur); op0, cur = op, w
            return s, ap(total, op0, cur)
        for _ in range(500):
            try:
                s, v = expr(limit, 0)
            except Big:
                continue
            except Zero:
                if mode != "zero": continue
                # 0 나눗셈이 든 식은 작은 조각으로 직접 만든다
                z = rng.choice(["0", "(3-3)", "[1/2]", "{2*0}"])
                pre = "+".join(str(rng.randint(1, 9)) for _ in range(rng.randint(0, max(0, (limit - 8) // 2))))
                s = (pre + "*" if pre else "") + rng.choice(["7", "(4+4)"]) + "/" + z
            if len(s) <= 200: break
        if mode == "brk":
            idx = [i for i, c in enumerate(s) if c in "()[]{}"]
            how = rng.choice(["del", "type", "add", "swap"])
            if how == "del" and idx:
                i = rng.choice(idx); s = s[:i] + s[i + 1:]
            elif how == "type" and idx:
                i = rng.choice(idx)
                group = "([{" if s[i] in "([{" else ")]}"
                s = s[:i] + rng.choice([c for c in group if c != s[i]]) + s[i + 1:]
            else:
                if rng.random() < .5:
                    i = rng.choice([i for i, c in enumerate(s) if c.isdigit() and (i == 0 or not s[i - 1].isdigit())])
                    s = s[:i] + rng.choice("([{") + s[i:]
                else:
                    i = rng.choice([i for i, c in enumerate(s) if c.isdigit() and (i + 1 == len(s) or not s[i + 1].isdigit())])
                    s = s[:i + 1] + rng.choice(")]}") + s[i + 1:]
        if not 1 <= len(s) <= 200: return make(k, size, rng)
        assert set(s) <= set("0123456789+-*/()[]{}")
        return s + "\n"

# 만든 입력은 지문의 조건을 다시 확인하고 내보낸다
from verify import checked
make = checked(104, make)
