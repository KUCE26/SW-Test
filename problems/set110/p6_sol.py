n, goal = map(int, input().split())
a = list(map(int, input().split()))
total = 0
left = 0
bestLength = 0
bestStart = 0
for right in range(n):
    total += a[right]
    while total >= goal:  # 조건을 만족하는 동안 왼쪽을 당김
        length = right - left + 1
        if bestLength == 0 or length < bestLength:  # 같으면 앞의 것 유지
            bestLength = length
            bestStart = left + 1
        total -= a[left]
        left += 1
if bestLength == 0:
    print(0)
else:
    print(bestLength, bestStart)
