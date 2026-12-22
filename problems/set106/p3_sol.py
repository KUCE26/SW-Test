from collections import deque

n, m = map(int, input().split())
adj = [[False] * (n + 1) for i in range(n + 1)]
for i in range(m):
    a, b = map(int, input().split())
    adj[a][b] = True
    adj[b][a] = True
dist = [-1] * (n + 1)
q = deque()
dist[1] = 0
q.append(1)
while q:
    v = q.popleft()
    for nxt in range(1, n + 1):
        if not adj[v][nxt] or dist[nxt] != -1:
            continue
        dist[nxt] = dist[v] + 1
        q.append(nxt)
far = 0
count = 0
lost = 0
for i in range(1, n + 1):
    if dist[i] == -1:
        lost += 1
    elif dist[i] > far:
        far = dist[i]
        count = 1
    elif dist[i] == far:
        count += 1
print(far, count, lost)
