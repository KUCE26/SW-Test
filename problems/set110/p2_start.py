from bisect import bisect_left

n, q = map(int, input().split())
a = list(map(int, input().split()))
queries = list(map(int, input().split()))
for i in range(q):
    x = queries[i]
    # ① 여기에 한 줄: x 이상인 첫 자리의 번호를 index 에 담으세요
    if i > 0:
        print(" ", end="")
    print(index + 1, end="")
print()
