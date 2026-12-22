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


n, q, limit = map(int, input().split())
capacity = [0] + list(map(int, input().split()))
parent = list(range(n + 1))
member = [1] * (n + 1)
answers = []  # 출력이 많아 모아서 한 번에
for i in range(q):
    command = list(map(int, input().split()))
    if command[0] == 1:
        a = findRoot(command[1])
        b = findRoot(command[2])
        if a == b or member[a] + member[b] > limit:  # 최대 서버 수를 넘으면 거절
            continue
        parent[a] = b
        member[b] += member[a]
        capacity[b] += capacity[a]
    else:
        a = findRoot(command[1])
        answers.append(f"{member[a]} {capacity[a]}")
print("\n".join(answers))
