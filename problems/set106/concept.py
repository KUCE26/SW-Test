from collections import deque

dist = [[-1] * m for i in range(n)]     # -1이면 아직 안 간 칸
q = deque()
dist[sr][sc] = 0
q.append((sr, sc))
while q:
    r, c = q.popleft()
    for d in range(4):
        nr = r + dr[d]
        nc = c + dc[d]
        if nr < 0 or nr >= n or nc < 0 or nc >= m:
            continue
        if grid[nr][nc] == 1 or dist[nr][nc] != -1:
            continue
        dist[nr][nc] = dist[r][c] + 1   # 넣을 때 표시
        q.append((nr, nc))
