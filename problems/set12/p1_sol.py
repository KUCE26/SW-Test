import sys

n = int(sys.stdin.readline())
a = list(map(int, sys.stdin.readline().split()))
total = 0
mx = 0
mn = 0
for i in range(n):
    x = a[i]
    total += x
    if i == 0 or x > mx:
        mx = x
    if i == 0 or x < mn:
        mn = x
print(f"합계: {total} 최댓값: {mx} 최솟값: {mn}")
