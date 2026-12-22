n = int(input())
dp = [0] * 35
dp[0] = 1
dp[1] = 1
dp[2] = 2
for i in range(3, n + 1):
    # ① 여기에 한 줄: dp[i] 구하기
print(dp[n])
