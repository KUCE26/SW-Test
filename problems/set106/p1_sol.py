from collections import deque

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]

n, m = map(int, input().split())
grid = [list(map(int, input().split())) for i in range(n)]
dist = [[0] * m for i in range(n)]
visited = [[False] * m for i in range(n)]
tr, tc = map(int, input().split())
q = deque()
visited[0][0] = True
q.append((0, 0))
while q:
    r, c = q.popleft()
    for d in range(4):
        nr = r + dr[d]
        nc = c + dc[d]
        if nr < 0 or nr >= n or nc < 0 or nc >= m:
            continue
        if grid[nr][nc] == 1 or visited[nr][nc]:
            continue
        visited[nr][nc] = True
        dist[nr][nc] = dist[r][c] + 1
        q.append((nr, nc))
if visited[tr - 1][tc - 1]:
    print(dist[tr - 1][tc - 1])
else:
    print(-1)
