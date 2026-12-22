n, m = map(int, input().split())
path = [0] * 10
found = 0


def solve(depth):
    global found
    if depth == m:
        print(*path[:m])
        found += 1
        return
    for p in range(1, n + 1):
        if depth > 0 and path[depth - 1] == p:  # 바로 앞 시간대와 같은 제품은 건너뜀
            continue
        path[depth] = p  # 다음 제품을 넣으면 덮어써져요
        solve(depth + 1)


solve(0)
if found == 0:
    print(-1)
