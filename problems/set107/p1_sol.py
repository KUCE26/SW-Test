n = int(input())
path = [0] * 10
used = [False] * 10


def solve(depth):
    if depth == n:
        print(*path[:n])
        return
    for i in range(1, n + 1):
        if used[i]:
            continue
        used[i] = True
        path[depth] = i
        solve(depth + 1)
        used[i] = False


solve(0)
