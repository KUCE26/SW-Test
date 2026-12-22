dr = [-1, 1, 0, 0]
dc = [0, 0, -1, 1]


def main():
    n, m, t = map(int, input().split())
    d, e, s, p = map(int, input().split())
    a = [list(map(int, input().split())) for i in range(n)]
    leaks = [list(map(int, input().split())) for i in range(p)]

    while t > 0:
        t -= 1
        for pr, pc in leaks:  # 1) 누출
            a[pr - 1][pc - 1] += s
        change = [[0] * m for i in range(n)]  # 2) 확산: 변화량만 따로 모으기
        for r in range(n):
            for c in range(m):
                for k in range(4):
                    nr = r + dr[k]
                    nc = c + dc[k]
                    if nr < 0 or nr >= n or nc < 0 or nc >= m:
                        continue
                    if a[r][c] < 0 or a[nr][nc] < 0 or a[nr][nc] >= a[r][c]:
                        continue
                    flow = (a[r][c] - a[nr][nc]) // d
                    change[r][c] -= flow
                    change[nr][nc] += flow
        for r in range(n):
            for c in range(m):
                if a[r][c] >= 0:
                    a[r][c] = max(0, a[r][c] + change[r][c] - e)  # 3) 증발
    total = 0
    big = 0
    for r in range(n):
        for c in range(m):
            if a[r][c] < 0:
                continue
            total += a[r][c]
            big = max(big, a[r][c])
    print(total, big)


main()
