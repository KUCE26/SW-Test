# 0 위, 1 오른쪽, 2 아래, 3 왼쪽
dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]

d = (d + 1) % 4  # 오른쪽으로 돌기
d = (d + 3) % 4  # 왼쪽으로 돌기

for t in range(1, T + 1):
    nr = r + dr[d]
    nc = c + dc[d]
    if nr < 0 or nr >= n or nc < 0 or nc >= m:
        pass  # 벽에 닿았을 때의 규칙
    else:
        r = nr
        c = nc
        # 도착한 칸의 규칙
# 동시에 바뀌면: 옛 배열을 읽고, 새 배열에 쓴 뒤 한꺼번에 옮겨요
