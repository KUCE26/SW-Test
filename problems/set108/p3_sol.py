n = int(input())
a = [0] + list(map(int, input().split()))
dp = [0] * (n + 1)  # dp[i]: i번 설비까지 봤을 때의 최대
dp[1] = a[1]
for i in range(2, n + 1):
    dp[i] = max(dp[i - 1], dp[i - 2] + a[i])  # 가동하지 않기 / 가동하기
print(dp[n])
