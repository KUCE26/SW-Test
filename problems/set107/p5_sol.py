n, k = map(int, input().split())
coin = list(map(int, input().split()))
best = 100  # 동전 수보다 큰 값


def solve(idx, total, cnt):
    global best
    if total > k or cnt >= best:  # 가지치기
        return
    if total == k:
        best = cnt
        return
    if idx == n:
        return
    solve(idx + 1, total + coin[idx], cnt + 1)
    solve(idx + 1, total, cnt)


solve(0, 0, 0)
if best == 100:
    print(-1)
else:
    print(best)
