n, m = map(int, input().split())
load = list(map(int, input().split()))
x = []
y = []
for i in range(m):
    u, v = map(int, input().split())
    x.append(u - 1)
    y.append(v - 1)

best = -1
for mask in range(1 << n):  # 켜진 비트가 첫째 랙
    count = 0
    diff = 0
    for i in range(n):
        if mask & (1 << i):
            count += 1
            diff += load[i]
        else:
            diff -= load[i]
    if count != n // 2:  # 정확히 반씩
        continue
    ok = True
    for i in range(m):
        if ((mask >> x[i]) & 1) == ((mask >> y[i]) & 1):  # 충돌 쌍이 같은 랙
            ok = False
    if ok and (best == -1 or abs(diff) < best):
        best = abs(diff)
print(best)
