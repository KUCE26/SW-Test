dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]

n, m = map(int, input().split())
r, c, d, k = map(int, input().split())
step = 0
while step < k:
    nr = r + dr[d]
    nc = c + dc[d]
    if nr < 0 or nr >= n or nc < 0 or nc >= m:
        break
    r = nr  # 안이면 실제로 이동
    c = nc
    step += 1
print(r, c, step)
