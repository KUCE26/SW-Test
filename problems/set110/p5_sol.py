n, target = map(int, input().split())
a = list(map(int, input().split()))
a.sort()
left = 0
right = n - 1
best = a[0] + a[1]
while left < right:
    total = a[left] + a[right]
    gap = abs(total - target)
    bestGap = abs(best - target)
    if gap < bestGap or (gap == bestGap and total < best):  # 동점이면 작은 합
        best = total
    if total < target:  # 더 커져야 함
        left += 1
    else:
        right -= 1
print(best)
