n, q = map(int, input().split())
child = [[] for i in range(n + 1)]
if n >= 2:
    bosses = list(map(int, input().split()))
    for i in range(2, n + 1):
        child[bosses[i - 2]].append(i)

# 재귀가 너무 깊어질 수 있어 스택으로 내려가요. order 에는 상급자가 먼저 담겨요
order = []
stack = [1]
while stack:
    node = stack.pop()
    order.append(node)
    for next_node in child[node]:
        stack.append(next_node)

# 거꾸로 보면 자식들의 크기가 먼저 구해져요
subSize = [0] * (n + 1)
for node in reversed(order):
    subSize[node] = 1  # 자기 자신
    for next_node in child[node]:
        subSize[node] += subSize[next_node]

for x in map(int, input().split()):
    print(subSize[x])
