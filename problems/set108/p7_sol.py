n, d = map(int, input().split())
a = list(map(int, input().split()))
dp = [0] * n  # dp[i]: i번 수를 마지막으로 고를 때의 최대 개수
best = 0
for i in range(n):
    dp[i] = 1
    for j in range(i):
        if a[j] < a[i] and a[i] - a[j] <= d:
            dp[i] = max(dp[i], dp[j] + 1)
    best = max(best, dp[i])
print(best)
