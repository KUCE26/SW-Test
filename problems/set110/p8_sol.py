from bisect import bisect_left


def main():
    n, k, must = map(int, input().split())
    x = list(map(int, input().split()))
    x.sort()
    q = bisect_left(x, must)
    low = 1
    high = x[n - 1] - x[0]
    answer = 0
    while low <= high:
        gap = (low + high) // 2
        count = 1  # 필수 위치
        last = must
        for i in range(q + 1, n):  # 오른쪽으로 설치
            if x[i] - last >= gap:
                count += 1
                last = x[i]
        last = must
        for i in range(q - 1, -1, -1):  # 왼쪽으로 설치
            if last - x[i] >= gap:
                count += 1
                last = x[i]
        if count >= k:
            answer = gap
            low = gap + 1
        else:
            high = gap - 1
    print(answer)


main()
