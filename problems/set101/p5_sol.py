n, k = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]

best = -10000000
br = 0
bc = 0
for r in range(n - k + 1):  # 구역이 밖으로 안 나가는 시작점만
    for c in range(n - k + 1):
        total = 0
        for i in range(r, r + k):
            for j in range(c, c + k):
                total += a[i][j]
        if total > best:  # 동점이면 먼저 찾은 곳 유지
            best = total
            br = r + 1
            bc = c + 1
print(best)
print(br, bc)
