dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def dfs(r, c, num):
    island[r][c] = num
    size = 1
    for d in range(4):
        nr = r + dr[d]
        nc = c + dc[d]
        if nr < 0 or nr >= n or nc < 0 or nc >= n:
            continue
        if grid[nr][nc] == 1 and island[nr][nc] == 0:
            size += dfs(nr, nc, num)
    return size


n = int(input())
grid = [list(map(int, input().split())) for i in range(n)]
island = [[0] * n for i in range(n)]  # 섬 번호 (0이면 없음)
area = [0] * (n * n + 1)
count = 0
biggest = 0
for i in range(n):
    for j in range(n):
        if grid[i][j] != 1 or island[i][j] != 0:
            continue
        count += 1
        area[count] = dfs(i, j, count)
        if area[count] > biggest:
            biggest = area[count]
best = 0
br = 0
bc = 0
for i in range(n):
    for j in range(n):
        if grid[i][j] != 0:
            continue
        used = []
        total = 1
        for d in range(4):
            nr = i + dr[d]
            nc = j + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= n or island[nr][nc] == 0:
                continue
            if island[nr][nc] in used:  # 같은 섬은 한 번만
                continue
            used.append(island[nr][nc])
            total += area[island[nr][nc]]
        if total < biggest:  # 떨어져 있는 큰 섬도 남아요
            total = biggest
        if total > best:
            best = total
            br = i + 1
            bc = j + 1
if br == 0:
    best = biggest
print(best, br, bc)
