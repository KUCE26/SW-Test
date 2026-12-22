from collections import deque

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def main():
    n, m, k = map(int, input().split())
    grid = []
    # 행, 열, 남은 도약 횟수
    dist = [[[-1] * (k + 1) for j in range(m)] for i in range(n)]
    q = deque()
    for i in range(n):
        grid.append(input())
        for j in range(m):
            if grid[i][j] == "S":
                dist[i][j][k] = 0
                q.append((i, j, k))
    while q:
        r, c, cur_left = q.popleft()
        now = dist[r][c][cur_left]
        if grid[r][c] == "E":
            print(now)
            return
        for step in range(1, 3):  # 1: 걷기, 2: 도약
            if step == 2 and cur_left == 0:
                continue
            for d in range(4):
                nr = r + dr[d] * step
                nc = c + dc[d] * step
                if nr < 0 or nr >= n or nc < 0 or nc >= m or grid[nr][nc] == "#":
                    continue
                left = cur_left - (step - 1)
                if grid[nr][nc] == "C":  # 다시 가득
                    left = k
                if dist[nr][nc][left] != -1:
                    continue
                dist[nr][nc][left] = now + 1
                q.append((nr, nc, left))
    print(-1)


main()
