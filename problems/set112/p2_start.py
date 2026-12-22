from collections import deque

n, m = map(int, input().split())
after = [[] for i in range(1001)]
indegree = [0] * 1001  # 아직 빌드하지 않은 선행 모듈의 수
for i in range(m):
    a, b = map(int, input().split())
    after[a].append(b)
    indegree[b] += 1
ready = deque()
for i in range(1, n + 1):
    if indegree[i] == 0:
        ready.append(i)
order = []
while ready:
    now = ready.popleft()
    order.append(now)
    for next_node in after[now]:
        # ① 여기에 한 줄: next_node 의 남은 선행 모듈 수를 하나 줄이세요
        if indegree[next_node] == 0:
            ready.append(next_node)
if len(order) < n:
    print(-1)
else:
    print(*order)
