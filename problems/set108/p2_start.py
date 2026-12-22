n = int(input())
score = [0] + list(map(int, input().split()))
dp = [0] * 1005
dp[0] = 0
dp[1] = score[1]
for i in range(2, n + 1):
    # ① 여기에 한 줄: 더 좋은 쪽에서 이동해 dp[i] 구하기
print(dp[n])
