#include <stdbool.h>
#include <stdio.h>

int n, m;
bool adj[101][101];
bool visited[101];

void dfs(int v) {
    visited[v] = true;
    printf("%d ", v);
    for (int next = 1; next <= n; next++) {
        if (adj[v][next] && !visited[next]) {
            // ① next 번 정점에서 이어서 탐색하세요
        }
    }
}

int main(void) {
    scanf("%d %d", &n, &m);
    for (int i = 0; i < m; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        adj[a][b] = true;
        adj[b][a] = true;
    }
    dfs(1);
    printf("\n");
    return 0;
}
