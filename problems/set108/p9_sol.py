n = int(input())
weights = list(map(int, input().split()))
a = [0] * 205
pre = [0] * 205                      # 누적 합
dp = [[0] * 205 for i in range(205)]  # dp[l][r]: l~r 더미를 하나로 만드는 최소 비용
for i in range(1, n + 1):
    a[i] = weights[i - 1]
    a[i + n] = a[i]  # 두 번 이어 붙여 원형 처리
for i in range(1, 2 * n + 1):
    pre[i] = pre[i - 1] + a[i]
for length in range(2, n + 1):
    for l in range(1, 2 * n - length + 2):
        r = l + length - 1
        dp[l][r] = 1000000000
        for k in range(l, r):
            x = pre[k] - pre[l - 1]  # 왼쪽 더미 무게
            y = pre[r] - pre[k]      # 오른쪽 더미 무게
            cost = dp[l][k] + dp[k + 1][r] + x + y + abs(x - y)
            dp[l][r] = min(dp[l][r], cost)
best = 1000000000
for l in range(1, n + 1):
    best = min(best, dp[l][l + n - 1])
print(best)
