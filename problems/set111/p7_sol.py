import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요


# 재귀가 너무 깊어질 수 있어 직접 만든 스택으로 돌아다녀요
def dfs(start):
    stack = [(start, 0)]  # (지금 노드, 바로 전 노드)
    while stack:
        node, came = stack.pop()
        for next_node, w in edge[node]:
            if next_node == came:  # 되돌아가지 않기
                continue
            dist[next_node] = dist[node] + w
            stack.append((next_node, node))


def farthest(start):
    dist[start] = 0
    dfs(start)
    best = start
    for i in range(1, n + 1):
        if dist[i] > dist[best]:
            best = i
    return best


n = int(input())
edge = [[] for i in range(n + 1)]
dist = [0] * (n + 1)
for i in range(n - 1):
    a, b, w = map(int, input().split())
    edge[a].append((b, w))
    edge[b].append((a, w))
one = farthest(1)    # 한쪽 끝
two = farthest(one)  # 반대쪽 끝
print(dist[two])
