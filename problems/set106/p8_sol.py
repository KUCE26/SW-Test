from collections import deque

dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def main():
    n, m = map(int, input().split())
    grid = []
    dist = [[-1] * m for i in range(n)]
    gate = [[] for i in range(10)]  # 숫자별 두 장치의 위치
    q = deque()
    er = 0
    ec = 0
    for i in range(n):
        grid.append(input())
        for j in range(m):
            x = grid[i][j]
            if x == "S":
                dist[i][j] = 0
                q.append((i, j))
            if x == "E":
                er = i
                ec = j
            if "1" <= x <= "9":
                gate[int(x)].append((i, j))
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
        x = grid[r][c]
        if "1" <= x <= "9":
            for nr, nc in gate[int(x)]:  # 짝 장치로 이동
                if dist[nr][nc] != -1:
                    continue
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    print(dist[er][ec])


main()
