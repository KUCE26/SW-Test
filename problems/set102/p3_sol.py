n, t = map(int, input().split())
a = list(map(int, input().split()))

best = a[0] + a[1] + a[2]
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            total = a[i] + a[j] + a[k]
            diff = abs(total - t)
            old = abs(best - t)
            # 더 가깝거나, 똑같이 가까우면 작은 합
            if diff < old or (diff == old and total < best):
                best = total
print(best)
