dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]


def main():
    n, k, t = map(int, input().split())
    r = [0] * k
    c = [0] * k
    w = [0] * k
    d = [0] * k
    for i in range(k):
        r[i], c[i], w[i], d[i] = map(int, input().split())
        r[i] -= 1
        c[i] -= 1
    while t > 0:
        t -= 1
        weight = [[0] * n for i in range(n)]  # 이번 초에 새로 만드는 격자
        dir_sum = [[0] * n for i in range(n)]
        for i in range(k):
            nr = r[i] + dr[d[i]]
            nc = c[i] + dc[d[i]]
            if nr < 0 or nr >= n or nc < 0 or nc >= n:
                d[i] = (d[i] + 2) % 4  # 정반대 방향
                nr = r[i] + dr[d[i]]
                nc = c[i] + dc[d[i]]
            weight[nr][nc] += w[i]
            dir_sum[nr][nc] += d[i]
        k = 0  # 격자에 남은 것만 다시 목록으로
        for i in range(n):
            for j in range(n):
                if weight[i][j] == 0:
                    continue
                r[k] = i
                c[k] = j
                w[k] = weight[i][j]
                d[k] = dir_sum[i][j] % 4
                k += 1
    heavy = 0
    for i in range(k):
        heavy = max(heavy, w[i])
    print(k, heavy)


main()
