n = int(input())
score = [0] + list(map(int, input().split()))
dp = [0] * 1005
dp[0] = 0
dp[1] = score[1]
for i in range(2, n + 1):
    dp[i] = max(dp[i - 1], dp[i - 2]) + score[i]
print(dp[n])
