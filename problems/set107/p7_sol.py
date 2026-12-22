n, k = map(int, input().split())
a = list(map(int, input().split()))
maxValue = -1000000000
minValue = 1000000000


# total: 이미 끝난 항들의 합, term: 지금 곱해 가는 항
def solve(idx, total, term, used):
    global maxValue, minValue
    if idx == n:
        maxValue = max(maxValue, total + term)
        minValue = min(minValue, total + term)
        return
    solve(idx + 1, total + term, a[idx], used)
    solve(idx + 1, total + term, -a[idx], used)  # 빼기는 음수 항으로
    if used < k:
        solve(idx + 1, total, term * a[idx], used + 1)


solve(1, 0, a[0], 0)
print(maxValue, minValue)
