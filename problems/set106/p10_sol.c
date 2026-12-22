#include <stdio.h>

int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

struct State {
    int r, c, has;
};

int main(void) {
    int n, m, t;
    scanf("%d %d %d", &n, &m, &t);
    char grid[30][32];
    int water[30][30];  // 물이 닿는 시각
    int dist[30][30][2];
    // 배열로 만든 큐 두 개: 물(wq)과 로봇(q)
    struct State wq[900], q[1800];
    int wHead = 0, wTail = 0, head = 0, tail = 0;
    for (int i = 0; i < n; i++) {
        scanf("%30s", grid[i]);
        for (int j = 0; j < m; j++) {
            water[i][j] = 1000000;
            dist[i][j][0] = dist[i][j][1] = -1;
            if (grid[i][j] == '*') {
                water[i][j] = 0;
                wq[wTail++] = (struct State){i, j, 0};
            }
            if (grid[i][j] == 'S') {
                dist[i][j][0] = 0;
                q[tail++] = (struct State){i, j, 0};
            }
        }
    }
    while (wHead < wTail) {  // 물 먼저
        struct State cur = wq[wHead++];
        for (int d = 0; d < 4; d++) {
            int nr = cur.r + dr[d];
            int nc = cur.c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m || grid[nr][nc] == '#') continue;
            if (water[nr][nc] != 1000000) continue;
            water[nr][nc] = water[cur.r][cur.c] + t;
            wq[wTail++] = (struct State){nr, nc, 0};
        }
    }
    while (head < tail) {
        struct State cur = q[head++];
        int now = dist[cur.r][cur.c][cur.has];
        if (cur.has == 1 && grid[cur.r][cur.c] == 'E') {
            printf("%d\n", now);
            return 0;
        }
        for (int d = 0; d < 4; d++) {
            int nr = cur.r + dr[d];
            int nc = cur.c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m || grid[nr][nc] == '#') continue;
            if (now + 1 >= water[nr][nc]) continue;  // 잠기기 전에만
            int has = cur.has;
            if (grid[nr][nc] == 'P') has = 1;
            if (dist[nr][nc][has] != -1) continue;
            dist[nr][nc][has] = now + 1;
            q[tail++] = (struct State){nr, nc, has};
        }
    }
    printf("-1\n");
    return 0;
}
