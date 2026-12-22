n = int(input())
total = 0
for i in range(n):
    row = list(map(int, input().split()))
    for j in range(n):
        x = row[j]
        edge = i == 0 or i == n - 1 or j == 0 or j == n - 1  # 테두리
        diag = i == j or i + j == n - 1  # 두 대각선
        if edge or diag:  # 겹쳐도 한 번만
            total += x
print(total)
