from collections import deque

dr = [-3, 3, 0, 0, -2, -2, 2, 2]
dc = [0, 0, -3, 3, -2, 2, -2, 2]

n = int(input())
grid = [input() for i in range(n)]
sr, sc = map(int, input().split())
tr, tc = map(int, input().split())
dist = [[-1] * n for i in range(n)]
q = deque()
dist[sr - 1][sc - 1] = 0
q.append((sr - 1, sc - 1))
while q:
    r, c = q.popleft()
    for d in range(8):  # 비행 8가지
        nr = r + dr[d]
        nc = c + dc[d]
        if nr < 0 or nr >= n or nc < 0 or nc >= n:
            continue
        if grid[nr][nc] == "#" or dist[nr][nc] != -1:
            continue
        dist[nr][nc] = dist[r][c] + 1
        q.append((nr, nc))
print(dist[tr - 1][tc - 1])
