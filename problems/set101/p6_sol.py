dr = [0, 1, 0, -1]  # 오른쪽, 아래, 왼쪽, 위 (시계 방향)
dc = [1, 0, -1, 0]

n, m, k = map(int, input().split())
a = [[0] * m for i in range(n)]  # 0 은 아직 안 채운 칸
r = 0
c = 0
d = 0
for i in range(n * m):
    a[r][c] = i % k + 1  # 1..K 반복
    nr = r + dr[d]
    nc = c + dc[d]
    if nr < 0 or nr >= n or nc < 0 or nc >= m or a[nr][nc] != 0:
        d = (d + 1) % 4  # 막히면 오른쪽으로 회전
        nr = r + dr[d]
        nc = c + dc[d]
    r = nr
    c = nc
for i in range(n):
    print(*a[i])
