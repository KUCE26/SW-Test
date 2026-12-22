n = int(input())
cost = [list(map(int, input().split())) for i in range(n)]
used = [False] * 10
best = 1000000
# seen[mask]: 같은 작업 묶음(mask)을 배정하고 여기까지 왔을 때의 가장 작은 합
seen = [1000000] * (1 << n)


def solve(r, total, mask):
    global best
    if total >= best:  # 이미 더 나쁘면 그만
        return
    if total >= seen[mask]:  # 같은 작업들을 더 짧게 배정한 적이 있으면 그만 (파이썬은 느려서 추가)
        return
    seen[mask] = total
    if r == n:
        best = total
        return
    for c in range(n):
        if used[c] or cost[r][c] == -1:  # 배정된 작업, 처리할 수 없는 작업 제외
            continue
        used[c] = True
        solve(r + 1, total + cost[r][c], mask | (1 << c))
        used[c] = False


solve(0, 0, 0)
if best == 1000000:
    print(-1)
else:
    print(best)
