n, m, d, k = map(int, input().split())


# 남은 행에서 x 이하인 칸의 수
def countUpTo(x):
    total = 0
    for i in range(1, n + 1):
        if i % d == 0:  # 지워진 행
            continue
        total += min(m, x // i)
    return total


low = 1
high = n * m
answer = n * m
while low <= high:
    mid = (low + high) // 2
    if countUpTo(mid) >= k:  # 더 작은 값도 되는지 보기
        answer = mid
        high = mid - 1
    else:
        low = mid + 1
print(answer, countUpTo(answer - 1))
