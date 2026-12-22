dr = [-1, 0, 1, 0]  # 위, 오른쪽, 아래, 왼쪽
dc = [0, 1, 0, -1]

n, m = map(int, input().split())
a = [list(map(int, input().split())) for r in range(n)]

for r in range(n):
    for c in range(m):
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]
            if nr < 0 or nr >= n or nc < 0 or nc >= m:  # 격자 밖
                continue
            # a[nr][nc] 를 사용
