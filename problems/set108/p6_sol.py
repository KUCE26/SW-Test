n, limit = map(int, input().split())
dp = [[0] * 1005 for i in range(2)]  # dp[압축 사용 여부][부피 한도] = 최대 가치
for i in range(n):
    w, v = map(int, input().split())
    half = (w + 1) // 2
    # 한 화물을 두 번 싣지 않도록 큰 부피부터
    for c in range(limit, half - 1, -1):
        dp[1][c] = max(dp[1][c], dp[0][c - half] + v)  # 이 화물을 압축
        if c >= w:
            dp[1][c] = max(dp[1][c], dp[1][c - w] + v)
            dp[0][c] = max(dp[0][c], dp[0][c - w] + v)
print(max(dp[0][limit], dp[1][limit]))
