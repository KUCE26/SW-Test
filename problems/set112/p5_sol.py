import heapq
import sys

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요

n, m = map(int, input().split())
after = [[] for i in range(n + 1)]
indegree = [0] * (n + 1)
for i in range(m):
    a, b = map(int, input().split())
    after[a].append(b)
    indegree[b] += 1
ready = []  # 번호 작은 것 먼저
for i in range(1, n + 1):
    if indegree[i] == 0:
        heapq.heappush(ready, i)
order = []
while ready:
    now = heapq.heappop(ready)
    order.append(now)
    for next_node in after[now]:
        indegree[next_node] -= 1
        if indegree[next_node] == 0:
            heapq.heappush(ready, next_node)
if len(order) < n:
    print(-1)
else:
    print(*order)
