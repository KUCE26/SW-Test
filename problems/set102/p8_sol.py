def main():
    n, m, k = map(int, input().split())
    a = [input() for i in range(n)]

    best = 0
    count = 0
    # 왼쪽 위 (r1, c1)와 오른쪽 아래 (r2, c2)를 모두 골라요
    for r1 in range(n):
        for c1 in range(m):
            for r2 in range(r1, n):
                for c2 in range(c1, m):
                    blocked = 0
                    for i in range(r1, r2 + 1):
                        for j in range(c1, c2 + 1):
                            if a[i][j] == "#":
                                blocked += 1
                    if blocked > k:
                        continue
                    area = (r2 - r1 + 1) * (c2 - c1 + 1)
                    if area > best:
                        best = area
                        count = 1  # 더 넓은 것이 나오면 다시 세기
                    elif area == best:
                        count += 1
    print(best, count)


main()
