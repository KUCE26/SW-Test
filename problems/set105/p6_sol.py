dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def dfs(r, c, got):
    global ways
    if grid[r][c] == 2:
        got += 1
    if r == n - 1 and c == m - 1:
        if got == total:  # 점검 지점을 모두 지난 경로만
            ways += 1
        return
    visited[r][c] = True
    for d in range(4):
        nr = r + dr[d]
        nc = c + dc[d]
        if nr < 0 or nr >= n or nc < 0 or nc >= m:
            continue
        if grid[nr][nc] == 1 or visited[nr][nc]:
            continue
        dfs(nr, nc, got)
    visited[r][c] = False  # 돌아올 때 표시 되돌리기


n, m = map(int, input().split())
grid = []
visited = [[False] * m for i in range(n)]
total = 0
ways = 0
for i in range(n):
    grid.append(list(map(int, input().split())))
    for j in range(m):
        if grid[i][j] == 2:
            total += 1
dfs(0, 0, 0)
print(ways)
