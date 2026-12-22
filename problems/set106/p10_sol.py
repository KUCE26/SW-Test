from collections import deque

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def main():
    n, m, t = map(int, input().split())
    grid = []
    water = [[1000000] * m for i in range(n)]  # 물이 닿는 시각
    dist = [[[-1, -1] for j in range(m)] for i in range(n)]
    wq = deque()
    q = deque()
    for i in range(n):
        grid.append(input())
        for j in range(m):
            if grid[i][j] == "*":
                water[i][j] = 0
                wq.append((i, j))
            if grid[i][j] == "S":
                dist[i][j][0] = 0
                q.append((i, j, 0))
    while wq:  # 물 먼저
        r, c = wq.popleft()
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m or grid[nr][nc] == "#":
                continue
            if water[nr][nc] != 1000000:
                continue
            water[nr][nc] = water[r][c] + t
            wq.append((nr, nc))
    while q:
        r, c, cur_has = q.popleft()
        now = dist[r][c][cur_has]
        if cur_has == 1 and grid[r][c] == "E":
            print(now)
            return
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m or grid[nr][nc] == "#":
                continue
            if now + 1 >= water[nr][nc]:  # 잠기기 전에만
                continue
            has = cur_has
            if grid[nr][nc] == "P":
                has = 1
            if dist[nr][nc][has] != -1:
                continue
            dist[nr][nc][has] = now + 1
            q.append((nr, nc, has))
    print(-1)


main()
