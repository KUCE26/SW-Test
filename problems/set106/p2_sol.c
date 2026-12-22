#include <stdbool.h>
#include <stdio.h>

bool adj[101][101];
int dist[101];

int main(void) {
    int n, m, s;
    scanf("%d %d %d", &n, &m, &s);
    for (int i = 0; i < m; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        adj[a][b] = true;
        adj[b][a] = true;
    }
    for (int i = 1; i <= n; i++) dist[i] = -1;
    int queue[101], head = 0, tail = 0;  // 배열로 만든 큐
    dist[s] = 0;
    queue[tail++] = s;
    while (head < tail) {
        int v = queue[head++];
        for (int next = 1; next <= n; next++) {
            if (!adj[v][next] || dist[next] != -1) continue;
            dist[next] = dist[v] + 1;
            queue[tail++] = next;
        }
    }
    for (int i = 1; i <= n; i++) printf("%d ", dist[i]);
    printf("\n");
    return 0;
}
