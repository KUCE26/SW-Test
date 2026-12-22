INF = 1000000000
n, m = map(int, input().split())
cost = [list(map(int, input().split())) for i in range(n)]
need = [0] * 12  # need[v]: v보다 먼저 들러야 하는 곳들의 비트
for i in range(m):
    a, b = map(int, input().split())
    need[b - 1] |= 1 << (a - 1)
dp = [[INF] * n for mask in range(1 << n)]  # dp[들른 곳][지금 위치] = 최소 시간
dp[1][0] = 0  # 물류 센터만 들른 상태
for mask in range(1, 1 << n):
    for u in range(n):
        if dp[mask][u] == INF:
            continue
        for v in range(1, n):
            if mask & (1 << v) or cost[u][v] == 0:
                continue
            if (mask & need[v]) != need[v]:  # 먼저 갈 곳이 남음
                continue
            nextMask = mask | (1 << v)
            dp[nextMask][v] = min(dp[nextMask][v], dp[mask][u] + cost[u][v])
best = INF
for u in range(1, n):
    if cost[u][0] == 0 or dp[(1 << n) - 1][u] == INF:
        continue
    best = min(best, dp[(1 << n) - 1][u] + cost[u][0])
if best == INF:
    print(-1)
else:
    print(best)
