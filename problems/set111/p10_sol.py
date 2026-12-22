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


def unite(a, b):
    global joinedPairs
    a = findRoot(a)
    b = findRoot(b)
    if a == b:
        return
    joinedPairs += member[a] * member[b]
    parent[a] = b
    member[b] += member[a]


n, m, k = map(int, input().split())
road_from = [0] * m
road_to = [0] * m
closed = [False] * m
for i in range(m):
    road_from[i], road_to[i] = map(int, input().split())
order = list(map(int, input().split()))
for i in range(k):
    order[i] -= 1
    closed[order[i]] = True
parent = list(range(n + 1))
member = [1] * (n + 1)
joinedPairs = 0  # 서로 갈 수 있는 도시 쌍의 수
for i in range(m):
    if not closed[i]:  # 끝까지 남는 도로
        unite(road_from[i], road_to[i])
total_pairs = n * (n - 1) // 2
answer = [0] * k
cut = -1  # 1번과 N번이 처음 끊기는 폐쇄 차례
for i in range(k - 1, -1, -1):  # 거꾸로 다시 잇기
    answer[i] = total_pairs - joinedPairs
    before = findRoot(1) == findRoot(n)
    unite(road_from[order[i]], road_to[order[i]])
    if not before and findRoot(1) == findRoot(n):
        cut = i + 1
if findRoot(1) != findRoot(n):  # 처음부터 못 감
    cut = 0
print(*answer)
print(cut)
