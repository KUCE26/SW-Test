import sys

sys.setrecursionlimit(20000)  # 100×100 칸까지 깊게 들어갈 수 있어요

n, m = 0, 0
grid = [[0] * 100 for i in range(100)]
visited = [[False] * 100 for i in range(100)]
dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def dfs(r, c):
    visited[r][c] = True          # 들어오자마자 방문 표시
    size = 1
    for d in range(4):
        nr = r + dr[d]
        nc = c + dc[d]
        if nr < 0 or nr >= n or nc < 0 or nc >= m:  # 범위 먼저
            continue
        if visited[nr][nc] or grid[nr][nc] == 0:
            continue
        size += dfs(nr, nc)       # 이어서 탐색
    return size                   # 이 덩어리의 칸 수
