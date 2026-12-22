#include <stdbool.h>
#include <stdio.h>

bool adj[101][101];
int dist[101];

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 0; i < m; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        adj[a][b] = true;
        adj[b][a] = true;
    }
    for (int i = 1; i <= n; i++) dist[i] = -1;
    int queue[101], head = 0, tail = 0;  // 배열로 만든 큐
    dist[1] = 0;
    queue[tail++] = 1;
    while (head < tail) {
        int v = queue[head++];
        for (int next = 1; next <= n; next++) {
            if (!adj[v][next] || dist[next] != -1) continue;
            dist[next] = dist[v] + 1;
            queue[tail++] = next;
        }
    }
    int far = 0, count = 0, lost = 0;
    for (int i = 1; i <= n; i++) {
        if (dist[i] == -1) lost++;
        else if (dist[i] > far) {
            far = dist[i];
            count = 1;
        } else if (dist[i] == far) {
            count++;
        }
    }
    printf("%d %d %d\n", far, count, lost);
    return 0;
}
