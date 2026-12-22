n, s = map(int, input().split())
a = list(map(int, input().split()))
count = 0
for i in range(n):
    for j in range(i + 1, n):
        if a[i] + a[j] == s:  # 쌍 하나당 한 번
            count += 1
print(count)
