import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요


# 재귀가 너무 깊어질 수 있어 반복문으로 대표를 찾아요
def findRoot(x):
    root = x
    while parent[root] != root:
        root = parent[root]
    while parent[x] != root:  # 지나온 칸을 대표에 바로 잇기
        above = parent[x]
        parent[x] = root
        x = above
    return root


n, m = map(int, input().split())
parent = list(range(n + 1))
member = [1] * (n + 1)
groups = n
biggest = 1
for i in range(m):
    a, b = map(int, input().split())
    a = findRoot(a)
    b = findRoot(b)
    if a == b:  # 이미 같은 그룹
        continue
    parent[a] = b
    member[b] += member[a]
    biggest = max(biggest, member[b])
    groups -= 1
print(groups, biggest)
