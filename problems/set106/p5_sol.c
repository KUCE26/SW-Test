#include <stdio.h>

int dist[100001];
int queue[100001];  // 배열로 만든 큐, 값마다 한 번만 들어가요

int main(void) {
    int s, t, limit;
    scanf("%d %d %d", &s, &t, &limit);
    for (int i = 0; i <= limit; i++) dist[i] = -1;
    int head = 0, tail = 0;
    dist[s] = 0;
    queue[tail++] = s;
    while (head < tail) {
        int x = queue[head++];
        int next[3] = {x + 3, x - 2, x * 2};
        for (int i = 0; i < 3; i++) {
            int y = next[i];
            if (y < 0 || y > limit || dist[y] != -1) continue;  // 범위 먼저
            dist[y] = dist[x] + 1;
            queue[tail++] = y;
        }
    }
    printf("%d\n", dist[t]);
    return 0;
}
