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


def cheaper(line):
    a, b, cost = line
    return cost


n, m, k = map(int, input().split())
lines = []  # (건물 a, 건물 b, 비용)
generators = list(map(int, input().split()))
for i in range(1, n + 1):
    generator = generators[i - 1]
    if generator >= 0:
        lines.append((0, i, generator))  # 발전기 = 0번(전력원)과 잇기
for i in range(m):
    a, b, cost = map(int, input().split())
    lines.append((a, b, cost))
for i in range(k):
    a, b = map(int, input().split())
    lines.append((a, b, 0))  # 이미 놓인 송전선은 비용 0
parent = list(range(n + 1))
lines.sort(key=cheaper)
total = 0
joined = 0
for a, b, cost in lines:
    a = findRoot(a)
    b = findRoot(b)
    if a == b:
        continue
    parent[a] = b
    total += cost
    joined += 1
if joined == n:
    print(total)
else:
    print(-1)
