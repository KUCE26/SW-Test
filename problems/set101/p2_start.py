dr = [-1, 1, 0, 0]  # 위, 아래, 왼쪽, 오른쪽
dc = [0, 0, -1, 1]

n, m = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]
r, c = map(int, input().split())
total = 0
for d in range(4):
    # ① 여기에 한 줄: 이웃의 행 nr 을 구하세요
    # ② 여기에 한 줄: 이웃의 열 nc 를 구하세요
    if nr < 0 or nr >= n or nc < 0 or nc >= m:  # 격자 밖은 건너뜀
        continue
    total += a[nr][nc]
print(total)
