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
        # ① 여기에 한 줄: 번호 i 를 다시 쓸 수 있게 되돌리기


solve(0)
