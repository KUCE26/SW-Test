n, m = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]

best = -1000000  # 음수 합도 있으므로 아주 작게 시작
num = 0
kind = "R"
for i in range(n):
    total = 0
    for j in range(m):
        total += a[i][j]
    if total > best:
        best = total
        kind = "R"
        num = i + 1
for j in range(m):
    total = 0
    for i in range(n):
        total += a[i][j]
    if total > best:  # 클 때만 바꿔서 동점이면 먼저 본 줄이 남아요
        best = total
        kind = "C"
        num = j + 1
print(kind, num, best)
