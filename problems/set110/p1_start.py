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
        # ① 여기에 한 줄: 가운데 값이 x 보다 작을 때 low 를 옮기세요
    else:
        # ② 여기에 한 줄: 가운데 값이 x 보다 클 때 high 를 옮기세요
print(position, count)
