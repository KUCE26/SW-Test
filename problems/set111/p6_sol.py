def depthOf(x):
    depth = 0
    while x != 1:
        x = parent[x]
        depth += 1
    return depth


n, q = map(int, input().split())
parent = [0, 0]  # 0번 칸과 1번 노드는 부모가 없어요
if n >= 2:
    parent += list(map(int, input().split()))
for i in range(q):
    a, b = map(int, input().split())
    depthA = depthOf(a)
    depthB = depthOf(b)
    steps = 0
    while depthA > depthB:  # 깊은 쪽 먼저 올려 높이 맞춤
        a = parent[a]
        depthA -= 1
        steps += 1
    while depthB > depthA:
        b = parent[b]
        depthB -= 1
        steps += 1
    while a != b:
        a = parent[a]
        b = parent[b]
        steps += 2
    print(a, steps)
