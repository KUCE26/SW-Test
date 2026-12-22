# 앞의 네 개는 십자, 뒤의 네 개는 X자
dr = [-1, 1, 0, 0, -1, -1, 1, 1]
dc = [0, 0, -1, 1, -1, 1, -1, 1]

n, k, cost = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]

best = -1000000
bl = 0
br = 0
bc = 0
shape = "+"
# 동점 규칙의 순서대로 반복: L, 모양, 행, 열
for length in range(1, k + 1):
    for s in range(2):
        for r in range(length, n - length):  # 팔이 안 나가는 중심만
            for c in range(length, n - length):
                total = a[r][c]
                for d in range(s * 4, s * 4 + 4):
                    for t in range(1, length + 1):
                        total += a[r + dr[d] * t][c + dc[d] * t]
                profit = total - cost * length
                if profit > best:  # 클 때만 갱신
                    best = profit
                    shape = "+" if s == 0 else "X"
                    bl = length
                    br = r + 1
                    bc = c + 1
print(best, shape, bl, br, bc)
