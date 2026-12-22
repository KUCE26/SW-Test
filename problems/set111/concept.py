import sys

sys.setrecursionlimit(200000)  # 깊은 트리는 재귀 한도를 늘려야 해요
parent = list(range(100005))  # 처음에는 parent[i] = i


def findRoot(x):
    if parent[x] == x:
        return x
    parent[x] = findRoot(parent[x])  # 경로 압축
    return parent[x]


def unite(a, b):
    a = findRoot(a)
    b = findRoot(b)
    if a == b:
        return False  # 이미 같은 무리
    parent[a] = b
    return True


# 트리 돌기: 자식 목록을 만들고 재귀
child = [[] for i in range(100005)]
subSize = [0] * 100005


def dfs(node):
    subSize[node] = 1
    for next_node in child[node]:
        dfs(next_node)
        subSize[node] += subSize[next_node]
