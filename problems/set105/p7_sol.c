#include <stdbool.h>
#include <stdio.h>

int n, m;
bool adj[101][101];
bool visited[101];
bool hasCycle;

void dfs(int v, int parent) {
    visited[v] = true;
    for (int next = 1; next <= n; next++) {
        if (!adj[v][next] || next == parent) continue;  // 지나온 케이블은 제외
        if (visited[next]) hasCycle = true;
        else dfs(next, v);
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
    int count = 0;
    for (int v = 1; v <= n; v++) {
        if (visited[v]) continue;
        hasCycle = false;  // 네트워크마다 새로 시작
        dfs(v, 0);
        if (hasCycle) count++;
    }
    printf("%d\n", count);
    return 0;
}
