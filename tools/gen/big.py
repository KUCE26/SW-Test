"""느린 풀이를 거르는 큰 입력. BIG[(단원, 번호)] = [만드는 함수(rng), …]
입력 280,000바이트 이하, 정답 8,000바이트 이하. 검사는 grow.py 와 verify.py 가 한다."""
from common import ln, rows, sample_edges

BIG = {}
def big(n, k):
    def reg(f):
        BIG.setdefault((n, k), []).append(f)
        return f
    return reg

def R(rng, c, a, b):
    return [rng.randint(a, b) for _ in range(c)]

def board(rng, n, m, a, b):
    return rows(R(rng, m, a, b) for _ in range(n))

def block(n, m, ch):
    return "".join(ch * m + "\n" for _ in range(n))

@big(101, 3)
def _(r): return ln(50, 50) + board(r, 50, 50, -100, 100)

@big(101, 7)
def _(r):
    s = ln(100, 100, 1300) + board(r, 100, 100, -9, 9)
    return s + "".join(ln(r.randint(1, 5), r.randint(1, 5), r.randint(95, 100), r.randint(95, 100)) for _ in range(1300))

@big(104, 3)
def _(r):  # 가운데부터 끝까지 연달아 지워진다
    h = "ab" * 24999 + "a"
    return h + h[::-1] + "qz\n"

@big(104, 4)
def _(r): return ln(1000) + "".join(r.choices(["W a\n", "W b\n", "D\n", "U\n"], [3, 3, 1, 2], k=1000))

@big(104, 5)
def _(r): return ln(1000) + "".join(f"{r.choice('AB')} {i}\n" if r.random() < .5 else "S\n" for i in range(1, 1001))

@big(104, 7)
def _(r):
    s = ln(1000)
    for i in range(1, 1001):
        t = r.choices("CSG", [6, 3, 1])[0]
        s += ln("C", i, r.randint(1, 5)) if t == "C" else "S\n" if t == "S" else ln("G", r.randint(1, 5))
    return s

@big(104, 8)
def _(r): return ln(2600) + ln([7] * 2600)  # 더 큰 값이 없어 끝까지 돈다 (출력 한도 때문에 N=2600)

@big(104, 9)
def _(r): return ln(100000, 1000000) + ln(R(r, 100000, 1, 9))

@big(105, 1)
def _(r): return ln(100, 1000) + rows(sample_edges(r, 100, 1000))

@big(105, 3)
def _(r): return ln(100, 1000) + rows(sample_edges(r, 100, 1000, True)) + ln(1, 100) + ln(list(range(1, 101)))

@big(105, 4)
def _(r): return ln(50, 50) + rows([1] * 50 for _ in range(50))

@big(105, 5)
def _(r): return ln(50, 50) + block(50, 50, "#")

@big(105, 8)
def _(r): return ln(50, 50) + "#" * 50 + "\n" + ("#" + "." * 48 + "#\n") * 48 + "#" * 50 + "\n"

@big(105, 9)
def _(r): return ln(50, 50, 1) + rows([i + j + 1 for j in range(50)] for i in range(50))  # 길이 지수적으로 많다

@big(106, 2)
def _(r): return ln(100, 500, 1) + rows(sample_edges(r, 100, 500))

@big(106, 3)
def _(r): return ln(100, 500) + rows(sample_edges(r, 100, 500))

@big(106, 6)
def _(r): return ln(50, 50) + "A" + "." * 49 + "\n" + ("." * 50 + "\n") * 48 + "." * 49 + "B\n"

@big(108, 2)
def _(r): return ln(1000) + ln(R(r, 1000, -100, 100))

@big(108, 3)
def _(r): return ln(10000) + ln(R(r, 10000, 0, 1000))

@big(108, 4)
def _(r): return ln(100000) + ln(R(r, 100000, -9, 9))

@big(108, 5)
def _(r): return ln(100, 100) + board(r, 100, 100, 0, 9)

@big(108, 7)
def _(r): return ln(1000, 10000) + ln(list(range(1, 1001)))

@big(109, 1)
def _(r): return ln(1000) + rows(zip(r.sample(range(1, 100000), 1000), R(r, 1000, 0, 1000)))

@big(109, 3)
def _(r):
    iv = [(2 * i, 2 * i + 1) for i in range(23000)]
    r.shuffle(iv)
    return ln(23000) + rows(iv)

@big(109, 4)
def _(r): return ln(69000) + ln(R(r, 69000, 1, 9)) + ln(R(r, 69000, 1, 9))

@big(109, 5)
def _(r): return ln(10000) + ln(R(r, 10000, 1, 1000))

@big(109, 7)
def _(r):
    iv = [(i, i + 1) for i in range(22000)]
    r.shuffle(iv)
    return ln(22000, 22000) + rows(iv)

@big(109, 8)
def _(r): return ln(69000, 69000, 9) + ln([9] * 69000) + ln([9] * 69000)  # 짝이 하나도 없다

@big(109, 9)
def _(r): return ln(1000, 1000, 1, 100) + ln(r.sample(range(1, 1001), 100)) + rows((r.randint(1, 1000), r.randint(1, 10000)) for _ in range(1000))

@big(109, 10)
def _(r): return ln(1000) + rows((r.randint(1, 1000), r.randint(1, 1000), int(r.random() < .5)) for _ in range(1000))

@big(110, 1)
def _(r):
    a = sorted(r.sample(range(1, 100001), 1000))
    return ln(1000, a[-1]) + ln(a)

@big(110, 2)
def _(r): return ln(1000, 1000) + ln(sorted(R(r, 1000, 1, 999))) + ln(R(r, 1000, 900, 1000))

@big(110, 3)
def _(r): return ln(100000, 600) + ln(sorted(R(r, 100000, 0, 9), reverse=True)) + ln(R(r, 600, 0, 10))

@big(110, 4)
def _(r): return ln(100000, 1000) + ln(R(r, 100000, 0, 9)) + rows((r.randint(1, 9), r.randint(99990, 100000)) for _ in range(1000))

@big(110, 5)
def _(r): return ln(100000, 2000000000) + ln(R(r, 100000, 0, 9))

@big(110, 6)
def _(r): return ln(100000, 10 ** 14) + ln(R(r, 100000, 1, 9))

@big(110, 7)
def _(r):  # 답 H 가 아주 작다
    a = R(r, 25000, 999000000, 1000000000)
    return ln(25000, sum(a) - 3 * 25000, 1) + ln(a)

@big(110, 8)
def _(r):  # 답(거리)이 아주 크다
    a = r.sample(range(0, 1000000001), 27000)
    return ln(27000, 2, min(a)) + ln(a)

@big(110, 9)
def _(r): return ln(100000, 100000, 100000) + ln(R(r, 100000, 1, 9))

@big(111, 1)
def _(r): return ln(1000, 100) + ln(list(range(1, 1000))) + ln([1000] * 100)

@big(111, 2)
def _(r):
    c = [(0, i, 1) for i in range(2, 27002)] + [(1, 1, r.choice([r.randint(2, 27001), r.randint(27002, 100000)])) for _ in range(600)]
    return ln(100000, len(c)) + rows(c)

@big(111, 4)
def _(r): return ln(10000, 1000) + ln(list(range(1, 10000))) + ln(R(r, 1000, 1, 100))

@big(111, 5)
def _(r): return ln(100000, 19000) + rows((i + 1, i) for i in range(1, 19001))

@big(111, 6)
def _(r): return ln(1000, 100) + ln(list(range(1, 1000))) + rows((1000, r.randint(1, 1000)) for _ in range(100))

@big(111, 7)
def _(r): return ln(10000) + rows((i, i + 1, r.randint(999000000, 1000000000)) for i in range(1, 10000))

@big(111, 8)
def _(r):
    c = [(1, i + 1, i) for i in range(1, 12001)] + [(2, r.randint(1, 65000)) for _ in range(300)] + [(2, 1)]
    return ln(65000, len(c), 65000) + ln(R(r, 65000, 0, 9)) + rows(c)

@big(111, 9)
def _(r):
    e = [(i, i + 1, r.randint(1, 10 ** 9)) for i in range(1, 1000)]
    while len(e) < 13000:
        e.append((*r.sample(range(1, 1001), 2), r.randint(1, 10 ** 9)))
    r.shuffle(e)
    old = [r.sample(range(1, 1001), 2) for _ in range(100)]
    return ln(1000, 13000, 100) + ln(R(r, 1000, 1, 10 ** 9)) + rows(e) + rows(old)

@big(111, 10)
def _(r):  # 겹친 다리만 무너져 끝까지 이어져 있다
    n, K = 15000, 3900
    e = [(i, i + 1) for i in range(1, n)] + [(i, i + 1) for i in range(1, K + 1)]
    return ln(n, len(e), K) + rows(e) + ln(list(range(n, n + K)))

@big(112, 1)
def _(r): return ln(63000) + "".join(f"1 {r.randint(1, 9)}\n" for _ in range(60000)) + "2\n" * 3000

@big(112, 2)
def _(r):
    e = sample_edges(r, 1000, 10000)
    e = list(dict.fromkeys((min(a, b), max(a, b)) for a, b in e))
    return ln(1000, len(e)) + rows(e)

@big(112, 3)
def _(r): return ln(3900, 1) + ln(R(r, 3900, 1, 9))

@big(112, 4)
def _(r): return ln(100000) + ln(R(r, 100000, 1, 9))

@big(112, 5)
def _(r): return ln(100000, 2) + ln(99999, 100000) + ln(100000, 99999)  # 끝에서야 순환을 만난다

@big(112, 6)
def _(r):  # 긴 길 두 개를 뒤에서부터 적었다
    n = 9000
    e = [(i, i + 1, r.randint(1, 99)) for i in range(n - 1, 0, -1)] + [(i + 1, i, r.randint(1, 99)) for i in range(1, n)]
    return ln(n, len(e), 1, n) + rows(e)

@big(112, 7)
def _(r): return ln(100, 100) + rows([0] * 100 for _ in range(100))

@big(112, 8)
def _(r):
    e = []
    while len(e) < 10000:
        a, b = r.sample(range(1, 101), 2)
        e.append((a, b, r.randint(1, 10 ** 9)))
    return ln(100, 10000, 100) + rows(e) + ln(list(range(1, 101)))

@big(112, 9)
def _(r):  # 마름모가 이어진 모양: 메모 없는 재귀는 지수 시간
    n = 9000
    e = [(i, i + d, r.randint(0, 9)) for i in range(1, n) for d in (1, 2) if i + d <= n]
    return ln(n, len(e)) + rows((0, r.randint(1, 9)) for _ in range(n)) + rows(e)

@big(112, 10)
def _(r):  # 모든 마을이 찻집
    n = 10000
    e = [(i, i + 1, r.randint(10 ** 6, 10 ** 7)) for i in range(1, n)]
    e += [(*r.sample(range(1, n + 1), 2), r.randint(10 ** 8, 10 ** 9)) for _ in range(2500)]
    r.shuffle(e)
    return ln(n, len(e), n) + ln(list(range(1, n + 1))) + rows(e)

@big(12, 1)
def _(r): return ln(25000) + ln(R(r, 25000, 999000000, 1000000000))

@big(12, 3)
def _(r): return ln(1000) + ln(R(r, 1000, -99, 99))

@big(12, 5)
def _(r):
    pool = ["".join(r.choices("abcdefghij", k=r.randint(1, 10))) for _ in range(300)]
    return ln(1000) + ln(r.choices(pool, k=1000))
