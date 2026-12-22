def main():
    n, need, k = map(int, input().split())
    h = list(map(int, input().split()))
    high = max(h)
    low = 0
    answer = -1
    while low <= high:
        mid = (low + high) // 2
        total = 0
        for x in h:
            if x - mid >= k:  # 짧은 조각은 버림
                total += x - mid
        if total >= need:
            answer = mid  # 가능하면 더 높여 보기
            low = mid + 1
        else:
            high = mid - 1
    print(answer)


main()
