def dfs(v, parent):
    global has_cycle
    visited[v] = True
    for nxt in range(1, n + 1):
        if not adj[v][nxt] or nxt == parent:  # 지나온 케이블은 제외
            continue
        if visited[nxt]:
            has_cycle = True
        else:
            dfs(nxt, v)


n, m = map(int, input().split())
adj = [[False] * (n + 1) for i in range(n + 1)]
visited = [False] * (n + 1)
has_cycle = False
for i in range(m):
    a, b = map(int, input().split())
    adj[a][b] = True
    adj[b][a] = True
count = 0
for v in range(1, n + 1):
    if visited[v]:
        continue
    has_cycle = False  # 네트워크마다 새로 시작
    dfs(v, 0)
    if has_cycle:
        count += 1
print(count)
