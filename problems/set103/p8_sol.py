n, q = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]

while q > 0:
    q -= 1
    r, c, length, d = map(int, input().split())
    r -= 1
    c -= 1
    old = [[0] * length for i in range(length)]  # 구역만 따로 복사
    for i in range(length):
        for j in range(length):
            old[i][j] = a[r + i][c + j]
    for i in range(length):
        for j in range(length):
            if d == 1:
                a[r + i][c + j] = old[length - 1 - j][i]  # 시계 방향
            else:
                a[r + i][c + j] = old[j][length - 1 - i]  # 반시계 방향
for i in range(n):
    print(*a[i])
