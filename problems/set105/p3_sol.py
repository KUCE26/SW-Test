def dfs(v):
    visited[v] = True
    for nxt in range(1, n + 1):
        if adj[v][nxt] and not visited[nxt]:
            dfs(nxt)


n, m = map(int, input().split())
adj = [[False] * (n + 1) for i in range(n + 1)]
visited = [False] * (n + 1)
for i in range(m):
    a, b = map(int, input().split())
    adj[a][b] = True  # 한쪽 방향만
s, k = map(int, input().split())
dfs(s)  # 한 번만 탐색
for t in map(int, input().split()):
    print("Y" if visited[t] else "N", end="")
print()
