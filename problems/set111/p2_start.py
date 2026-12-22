import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요
sys.setrecursionlimit(200000)  # 파이썬은 재귀를 깊게 들어가려면 한도를 늘려야 해요


def findRoot(x):
    if parent[x] == x:
        return x
    # ① 여기에 한 줄: 대표를 재귀로 찾아 parent[x] 에 저장하세요
    return parent[x]


n, q = map(int, input().split())
parent = list(range(n + 1))
answers = []  # 출력이 많아 모아서 한 번에
for i in range(q):
    kind, a, b = map(int, input().split())
    rootA = findRoot(a)
    rootB = findRoot(b)
    if kind == 0:
        parent[rootA] = rootB
    else:
        answers.append("YES" if rootA == rootB else "NO")
print("\n".join(answers))
