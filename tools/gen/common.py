"""생성기 공통 도구."""
import string
LIMIT = 2500

def pick(size, rng, s, m, l):
    a, b = {"s": s, "m": m, "l": l}[size]
    return rng.randint(a, b)

def ln(*v):
    """값(또는 목록)들을 한 줄로."""
    out = []
    for x in v:
        out.extend(x) if isinstance(x, (list, tuple)) else out.append(x)
    return " ".join(map(str, out)) + "\n"

def rows(g):
    return "".join(ln(r) for r in g)

def strs(g):
    return "".join("".join(r) + "\n" for r in g)

def inr(x, a, b):
    if isinstance(x, (list, tuple)):
        for y in x:
            inr(y, a, b)
    else:
        assert a <= x <= b, (x, a, b)
    return x

def ints(rng, n, a, b):
    """n개 정수. 가끔 경계/같은 값 위주."""
    t = rng.random()
    if t < .08:
        return [b] * n
    if t < .16:
        return [a] * n
    if t < .30:
        pool = [a, b, rng.randint(a, b)]
        return [rng.choice(pool) for _ in range(n)]
    if t < .45:
        c = rng.randint(a, b)
        return [rng.randint(c, min(b, c + 3)) for _ in range(n)]
    return [rng.randint(a, b) for _ in range(n)]

def mat(rng, n, m, a, b):
    v = ints(rng, n * m, a, b)
    return [v[i * m:(i + 1) * m] for i in range(n)]

def chars(rng, n, m, weights):
    ks = list(weights)
    return [rng.choices(ks, [weights[k] for k in ks], k=m) for _ in range(n)]

def pairs(n, directed=False):
    return [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b and (directed or a < b)]

def sample_edges(rng, n, m, directed=False):
    """서로 다른 간선 m개 (a != b). 방향 없음이면 (a,b),(b,a)를 같은 것으로."""
    total = n * (n - 1) // (1 if directed else 2)
    m = min(m, total)
    seen, res = set(), []
    while len(res) < m:
        a, b = rng.randint(1, n), rng.randint(1, n)
        key = (a, b) if directed else (min(a, b), max(a, b))
        if a != b and key not in seen:
            seen.add(key)
            res.append((a, b))
    return res

def tree_parents(rng, n):
    """1번이 뿌리인 무작위 트리. {자식: 부모}. 부모 번호가 더 클 수도 있다."""
    order = list(range(2, n + 1))
    if rng.random() < .6:
        rng.shuffle(order)
    order = [1] + order
    shape = rng.choice(["rand", "rand", "chain", "star", "deep", "bin"])
    par = {}
    for i in range(1, n):
        if shape == "chain": j = i - 1
        elif shape == "star": j = 0
        elif shape == "deep": j = rng.randint(max(0, i - 3), i - 1)
        elif shape == "bin": j = (i - 1) // 2
        else: j = rng.randint(0, i - 1)
        par[order[i]] = order[j]
    return par
