def main():
    n, m, row_cost, col_cost = map(int, input().split())
    a = [list(map(int, input().split())) for i in range(n)]

    best = -1000000
    for mask in range(1 << n):  # 반전할 행을 먼저 정해요
        score = 0
        for i in range(n):
            if mask & (1 << i):
                score -= row_cost
        for j in range(m):
            total = 0
            for i in range(n):
                if mask & (1 << i):
                    total -= a[i][j]
                else:
                    total += a[i][j]
            score += max(total, -total - col_cost)  # 열마다 따로 더 좋은 쪽
        best = max(best, score)
    print(best)


main()
