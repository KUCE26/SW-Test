from collections import deque

dx = [1, -1, 0, 0]
dy = [0, 0, 1, -1]

n, m = map(int, input().split())
grid = [list(map(int, input().split())) for i in range(n)]
dist = [[-1] * m for i in range(n)]
q = deque()
dist[0][0] = 0
q.append((0, 0))
while q:
    x, y = q.popleft()
    for d in range(4):
        nx = x + dx[d]
        ny = y + dy[d]
        if nx < 0 or nx >= n or ny < 0 or ny >= m:
            continue
        if grid[nx][ny] == 1 or dist[nx][ny] != -1:
            continue
        dist[nx][ny] = dist[x][y] + 1
        q.append((nx, ny))
print(dist[n - 1][m - 1])
