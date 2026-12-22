dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


# 칸이 2500개까지라 재귀 대신 직접 만든 스택으로 탐색해요
def dfs(sr, sc):
    visited[sr][sc] = True
    stack = [(sr, sc)]
    while stack:
        r, c = stack.pop()
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m:
                continue
            if grid[nr][nc] == 1 and not visited[nr][nc]:
                visited[nr][nc] = True
                stack.append((nr, nc))


n, m = map(int, input().split())
grid = [list(map(int, input().split())) for i in range(n)]
visited = [[False] * m for i in range(n)]
count = 0
for i in range(n):
    for j in range(m):
        if grid[i][j] == 1 and not visited[i][j]:  # 새 묶음 발견
            count += 1
            dfs(i, j)
print(count)
