import sys
from collections import deque

input = sys.stdin.readline  # 줄이 많아 빠른 입력을 써요

n, m = map(int, input().split())
ready = [0] * (n + 1)  # ready: 가장 이른 시작 시각
length = [0] * (n + 1)
for i in range(1, n + 1):
    ready[i], length[i] = map(int, input().split())
after = [[] for i in range(n + 1)]
indegree = [0] * (n + 1)
for i in range(m):
    a, b, delay = map(int, input().split())
    after[a].append((b, delay))
    indegree[b] += 1
q = deque()
for i in range(1, n + 1):
    if indegree[i] == 0:
        q.append(i)
done = 0
last = 0
latest = 0
while q:
    now = q.popleft()
    done += 1
    finish = ready[now] + length[now]
    if finish > latest or (finish == latest and now < last):
        latest = finish
        last = now
    for next_node, delay in after[now]:
        ready[next_node] = max(ready[next_node], finish + delay)  # 가장 늦는 조건
        indegree[next_node] -= 1
        if indegree[next_node] == 0:
            q.append(next_node)
if done < n:
    print(-1)
else:
    print(latest, last)
