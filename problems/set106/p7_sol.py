from collections import deque

dr = [1, 0, 0, -1]
dc = [0, -1, 1, 0]
name = ["D", "L", "R", "U"]


def main():
    n, m = map(int, input().split())
    grid = []
    dist = [[-1] * m for i in range(n)]
    sr = 0
    sc = 0
    q = deque()
    for i in range(n):
        grid.append(input())
        for j in range(m):
            if grid[i][j] == "S":
                sr = i
                sc = j
            if grid[i][j] == "E":  # 거꾸로: 도착 칸에서 출발
                dist[i][j] = 0
                q.append((i, j))
    while q:
        r, c = q.popleft()
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m:
                continue
            if grid[nr][nc] == "#" or dist[nr][nc] != -1:
                continue
            dist[nr][nc] = dist[r][c] + 1
            q.append((nr, nc))
    if dist[sr][sc] == -1:
        print(-1)
        return
    print(dist[sr][sc])
    r = sr
    c = sc
    while dist[r][c] > 0:
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m:
                continue
            if dist[nr][nc] != dist[r][c] - 1:
                continue
            print(name[d], end="")  # 앞선 글자부터 확인
            r = nr
            c = nc
            break
    print()


main()
