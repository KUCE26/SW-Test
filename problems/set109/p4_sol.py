n = int(input())
shaft = list(map(int, input().split()))
bearing = list(map(int, input().split()))
shaft.sort()
bearing.sort()
total = 0
for i in range(n):
    total += abs(shaft[i] - bearing[i])  # 같은 순위끼리
print(total)
