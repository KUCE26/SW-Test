n, m, s, f = map(int, input().split())
interfere = [[False] * 11 for i in range(11)]
shared = [[False] * 11 for i in range(11)]
channel = [0] * 11  # 0 은 아직 배정하지 않은 기지국


# v번 기지국에 채널 c 를 배정해도 되는지 (이미 배정한 기지국과만 비교)
def canAssign(v, c):
    for u in range(1, n + 1):
        if channel[u] == 0 or u == v:
            continue
        if interfere[v][u] and channel[u] == c:
            return False
        if shared[v][u] and channel[u] != c:
            return False
    return True


def solve(v, k):
    if v > n:
        return True
    if channel[v] != 0:  # 이미 정해진 기지국
        return solve(v + 1, k)
    for c in range(1, k + 1):
        if not canAssign(v, c):
            continue
        channel[v] = c
        ok = solve(v + 1, k)
        channel[v] = 0
        if ok:
            return True
    return False


def main():
    for i in range(m):
        a, b = map(int, input().split())
        interfere[a][b] = interfere[b][a] = True
    for i in range(s):
        a, b = map(int, input().split())
        shared[a][b] = shared[b][a] = True
    low = 1
    for i in range(f):
        v, x = map(int, input().split())
        channel[v] = x
        low = max(low, x)
    # 처음부터 정해진 기지국끼리 규칙을 어기면 불가능
    for v in range(1, n + 1):
        if channel[v] != 0 and not canAssign(v, channel[v]):
            print(-1)
            return
    for k in range(low, n + 1):
        if solve(1, k):
            print(k)
            return
    print(-1)


main()
