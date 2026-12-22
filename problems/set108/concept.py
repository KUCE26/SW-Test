n = int(input())
a = [0] + list(map(int, input().split()))

dp = [0] * 1005   # dp[i]: i번까지 봤을 때의 답 (뜻을 먼저 정해요)

dp[0] = 0         # 가장 작은 경우는 직접
dp[1] = a[1]
for i in range(2, n + 1):
    # 마지막 선택을 나눠 보고 그중 좋은 것
    dp[i] = max(dp[i - 1], dp[i - 2] + a[i])

print(dp[n])
