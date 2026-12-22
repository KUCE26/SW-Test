import heapq

dx = [1, -1, 0, 0]
dy = [0, 0, 1, -1]

n, m = map(int, input().split())
height = [list(map(int, input().split())) for i in range(n)]
cost = [[-1] * m for i in range(n)]
cost[0][0] = 0
pq = [(0, 0)]  # (비용, 칸 번호)
while pq:
    d, cell = heapq.heappop(pq)
    x = cell // m
    y = cell % m
    if d > cost[x][y]:
        continue
    for direction in range(4):
        nx = x + dx[direction]
        ny = y + dy[direction]
        if nx < 0 or nx >= n or ny < 0 or ny >= m:
            continue
        step = 1
        if height[nx][ny] > height[x][y]:  # 오르막
            step += height[nx][ny] - height[x][y]
        if cost[nx][ny] == -1 or d + step < cost[nx][ny]:
            cost[nx][ny] = d + step
            heapq.heappush(pq, (d + step, nx * m + ny))
print(cost[n - 1][m - 1])
