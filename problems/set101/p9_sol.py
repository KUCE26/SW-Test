n, m, q = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]

while q > 0:
    q -= 1
    line = input().split()
    cmd = line[0]
    nn = n
    nm = m
    if cmd == "T":
        nn, nm = nm, nn
    b = [[0] * nm for i in range(nn)]  # 바뀐 배열을 따로 만들어요
    x = 0
    k = 0
    if cmd == "R" or cmd == "C":
        x = int(line[1]) - 1
        k = int(line[2])
    for i in range(nn):
        for j in range(nm):
            # 새 칸 (i, j)에 올 수를 옛 배열에서 가져오기
            if cmd == "H":
                b[i][j] = a[i][m - 1 - j]
            elif cmd == "V":
                b[i][j] = a[n - 1 - i][j]
            elif cmd == "T":
                b[i][j] = a[j][i]
            elif cmd == "R" and i == x:
                b[i][j] = a[i][(j - k % m + m) % m]
            elif cmd == "C" and j == x:
                b[i][j] = a[(i - k % n + n) % n][j]
            else:
                b[i][j] = a[i][j]
    n = nn
    m = nm
    a = b
for i in range(n):
    print(*a[i])
