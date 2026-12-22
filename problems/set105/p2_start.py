dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def paint(r, c, old):
    # ① 지금 칸을 새 색 k 로 칠하세요
    for d in range(4):
        nr = r + dr[d]
        nc = c + dc[d]
        if nr < 0 or nr >= n or nc < 0 or nc >= m:
            continue
        if grid[nr][nc] == old:
            paint(nr, nc, old)


n, m = map(int, input().split())
grid = [list(map(int, input().split())) for i in range(n)]
r, c, k = map(int, input().split())
paint(r - 1, c - 1, grid[r - 1][c - 1])
for i in range(n):
    print(*grid[i])
