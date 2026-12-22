n, k, errorLimit = map(int, input().split())
a = list(map(int, input().split()))
count = {}  # 구간 안 장비 번호별 개수
left = 0
errors = 0
bestLength = 0
bestStart = 0
for right in range(n):
    if a[right] == 0:
        errors += 1
    else:
        count[a[right]] = count.get(a[right], 0) + 1
    while len(count) > k or errors > errorLimit:
        if a[left] == 0:
            errors -= 1
        else:
            count[a[left]] -= 1
            if count[a[left]] == 0:
                del count[a[left]]  # 가짓수에서 빼기
        left += 1
    if right - left + 1 > bestLength:
        bestLength = right - left + 1
        bestStart = left + 1
print(bestLength, bestStart)
