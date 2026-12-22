dr = [-1, 1, 0, 0]  # 위, 아래, 왼쪽, 오른쪽
dc = [0, 0, -1, 1]

n, m = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]
r, c = map(int, input().split())
total = 0
for d in range(4):
    nr = r + dr[d]
    nc = c + dc[d]
    if nr < 0 or nr >= n or nc < 0 or nc >= m:  # 격자 밖은 건너뜀
        continue
    total += a[nr][nc]
print(total)
