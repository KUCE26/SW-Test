import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요

n, m, f = map(int, input().split())
FAR = 1000000000000
dist = [[FAR] * (n + 1) for i in range(n + 1)]
for i in range(1, n + 1):
    dist[i][i] = 0
for i in range(m):
    a, b, c = map(int, input().split())
    dist[a][b] = min(dist[a][b], c)  # 한 방향, 가장 짧은 것
place = list(map(int, input().split()))
for k in range(1, n + 1):  # 거쳐 가는 곳이 바깥
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
best = -1
bestTime = FAR
for v in range(1, n + 1):
    latest = 0
    for i in range(f):
        latest = max(latest, dist[place[i]][v])
    if latest < bestTime:  # 같으면 작은 번호 유지
        bestTime = latest
        best = v
if best == -1:
    print(-1)
else:
    print(best, bestTime)
