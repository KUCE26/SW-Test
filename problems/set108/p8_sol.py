a = input().strip()
b = input().strip()
n = len(a)
m = len(b)
# dp[i][j]: A의 앞 i글자, B의 앞 j글자로 얻는 최대 점수
dp = [[0] * (m + 1) for i in range(n + 1)]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  # 한쪽 글자를 버림
        if a[i - 1] == b[j - 1]:
            c = a[i - 1]
            point = 1
            if c in "aeiou":
                point = 3
            dp[i][j] = max(dp[i][j], dp[i - 1][j - 1] + point)
print(dp[n][m])
