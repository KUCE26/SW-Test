from collections import deque

n, m, s = map(int, input().split())
adj = [[False] * (n + 1) for i in range(n + 1)]
for i in range(m):
    a, b = map(int, input().split())
    adj[a][b] = True
    adj[b][a] = True
dist = [-1] * (n + 1)
q = deque()
dist[s] = 0
q.append(s)
while q:
    v = q.popleft()
    for nxt in range(1, n + 1):
        if not adj[v][nxt] or dist[nxt] != -1:
            continue
        dist[nxt] = dist[v] + 1
        q.append(nxt)
for i in range(1, n + 1):
    print(dist[i], end=" ")
print()
