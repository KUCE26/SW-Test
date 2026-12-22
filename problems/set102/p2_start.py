n, w = map(int, input().split())
a = list(map(int, input().split()))
best = 0
for mask in range(1 << n):  # 부분집합 하나가 mask 하나
    total = 0
    for i in range(n):
        # ① 여기에 한 줄: i 번이 들어 있는지 묻는 if 문을 : 까지 쓰세요
            total += a[i]
    if total <= w and total > best:
        best = total
print(best)
