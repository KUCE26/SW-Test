dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


# 경로가 2500칸까지 이어질 수 있어 재귀 대신 직접 만든 스택을 써요
def dfs(sr, sc):
    stack = [(sr, sc)]
    while stack:
        r, c = stack[-1]
        if length[r][c] != 0:  # 이미 구한 칸
            stack.pop()
            continue
        higher = []  # 올라갈 수 있는 이웃
        ready = True
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m:
                continue
            up = h[nr][nc] - h[r][c]
            if up <= 0 or up > limit:
                continue
            higher.append((nr, nc))
            if length[nr][nc] == 0:  # 이웃을 먼저 구해야 해요
                stack.append((nr, nc))
                ready = False
        if not ready:
            continue
        stack.pop()
        length[r][c] = 1
        cnt[r][c] = 1
        for nr, nc in higher:
            if length[nr][nc] + 1 > length[r][c]:
                length[r][c] = length[nr][nc] + 1
                cnt[r][c] = cnt[nr][nc]
            elif length[nr][nc] + 1 == length[r][c]:
                cnt[r][c] = (cnt[r][c] + cnt[nr][nc]) % 10007


n, m, limit = map(int, input().split())
h = [list(map(int, input().split())) for i in range(n)]
length = [[0] * m for i in range(n)]  # 이 칸에서 시작하는 가장 긴 경로 (0이면 아직 모름)
cnt = [[0] * m for i in range(n)]  # 그런 경로의 수
best = 0
ways = 0
for i in range(n):
    for j in range(m):
        dfs(i, j)
        if length[i][j] > best:
            best = length[i][j]
            ways = cnt[i][j]
        elif length[i][j] == best:
            ways = (ways + cnt[i][j]) % 10007
print(best, ways)
