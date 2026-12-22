from collections import deque

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def bfs(kind, k):
    q = deque()
    for i in range(n):
        for j in range(m):
            if grid[i][j] == kind:  # 모든 충전소에서 동시에 출발
                dist[k][i][j] = 0
                q.append((i, j))
    while q:
        r, c = q.popleft()
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m:
                continue
            if grid[nr][nc] == "#" or dist[k][nr][nc] != -1:
                continue
            dist[k][nr][nc] = dist[k][r][c] + 1
            q.append((nr, nc))


n, m = map(int, input().split())
grid = [input() for i in range(n)]
dist = [[[-1] * m for i in range(n)] for k in range(2)]
bfs("A", 0)
bfs("B", 1)
only_a = 0
only_b = 0
both = 0
for i in range(n):
    for j in range(m):
        a = dist[0][i][j]
        b = dist[1][i][j]
        if a == -1 and b == -1:
            continue
        if b == -1 or (a != -1 and a < b):
            only_a += 1
        elif a == -1 or b < a:
            only_b += 1
        else:
            both += 1
print(only_a, only_b, both)
