dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


# 칸이 2500개까지라 재귀 대신 직접 만든 스택으로 탐색해요
def dfs(sr, sc):
    visited[sr][sc] = True
    stack = [(sr, sc)]
    size = 0
    while stack:
        r, c = stack.pop()
        size += 1
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m:
                continue
            if grid[nr][nc] == "." and not visited[nr][nc]:
                visited[nr][nc] = True
                stack.append((nr, nc))
    return size


n, m = map(int, input().split())
grid = [input() for i in range(n)]
visited = [[False] * m for i in range(n)]
for i in range(n):  # 가장자리에서 먼저 지우기
    for j in range(m):
        edge = i == 0 or i == n - 1 or j == 0 or j == m - 1
        if edge and grid[i][j] == "." and not visited[i][j]:
            dfs(i, j)
count = 0
cells = 0
for i in range(n):
    for j in range(m):
        if grid[i][j] != "." or visited[i][j]:
            continue
        count += 1
        cells += dfs(i, j)
print(count, cells)
