n, m = map(int, input().split())
grid = [list(map(int, input().split())) for i in range(n)]
dp = [[0] * m for i in range(n)]
for i in range(n):
    for j in range(m):
        if i == 0 and j == 0:
            dp[i][j] = grid[i][j]
        elif i == 0:
            dp[i][j] = dp[i][j - 1] + grid[i][j]  # 맨 윗줄은 왼쪽에서만
        elif j == 0:
            dp[i][j] = dp[i - 1][j] + grid[i][j]  # 맨 왼쪽은 위에서만
        else:
            dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + grid[i][j]
print(dp[n - 1][m - 1])
