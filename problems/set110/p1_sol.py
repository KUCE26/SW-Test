n, x = map(int, input().split())
a = list(map(int, input().split()))
low = 0
high = n - 1
position = -1
count = 0
while low <= high:
    mid = (low + high) // 2
    count += 1
    if a[mid] == x:
        position = mid + 1
        break
    if a[mid] < x:
        low = mid + 1
    else:
        high = mid - 1
print(position, count)
