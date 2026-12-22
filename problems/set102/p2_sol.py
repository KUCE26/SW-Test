n, w = map(int, input().split())
a = list(map(int, input().split()))
best = 0
for mask in range(1 << n):  # 부분집합 하나가 mask 하나
    total = 0
    for i in range(n):
        if mask & (1 << i):
            total += a[i]
    if total <= w and total > best:
        best = total
print(best)
