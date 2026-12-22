def dfs(v):
    visited[v] = True
    print(v, end=" ")
    for nxt in range(1, n + 1):
        if adj[v][nxt] and not visited[nxt]:
            # ① nxt 번 정점에서 이어서 탐색하세요


n, m = map(int, input().split())
adj = [[False] * (n + 1) for i in range(n + 1)]
visited = [False] * (n + 1)
for i in range(m):
    a, b = map(int, input().split())
    adj[a][b] = True
    adj[b][a] = True
dfs(1)
print()
