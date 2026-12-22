from bisect import bisect_left

n, q = map(int, input().split())
a = list(map(int, input().split()))
queries = list(map(int, input().split()))
for i in range(q):
    x = queries[i]
    index = bisect_left(a, x)
    if i > 0:
        print(" ", end="")
    print(index + 1, end="")
print()
