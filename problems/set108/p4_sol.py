n = int(input())
a = list(map(int, input().split()))
cur = a[0]   # i번 날에서 끝나는 구간의 최대 합
best = a[0]  # 전부 음수일 수 있어 0이 아니라 첫 값으로 시작
for i in range(1, n):
    cur = max(cur + a[i], a[i])  # 이어 붙이기 / 새로 시작
    best = max(best, cur)
print(best)
