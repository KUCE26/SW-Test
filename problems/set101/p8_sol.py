# (r, c)에서 시작하는 세로 h, 가로 w 구역에 겹치는 수가 없는지 검사
def good(r, c, h, w):
    seen = [False] * 17
    for i in range(r, r + h):
        for j in range(c, c + w):
            if seen[a[i][j]]:
                return False
            seen[a[i][j]] = True
    return True  # N칸에 겹침이 없으면 1..N이 모두 있어요


def check():
    for i in range(n):
        if not good(i, 0, 1, n):
            return f"ROW {i + 1}"
    for j in range(n):
        if not good(0, j, n, 1):
            return f"COL {j + 1}"
    for b in range(n):
        # 구역 줄에는 구역이 h개 있어요
        if not good(b // h * h, b % h * w, h, w):
            return f"BOX {b + 1}"
    return "OK"


h, w = map(int, input().split())
n = h * w
a = [list(map(int, input().split())) for i in range(n)]
print(check())
