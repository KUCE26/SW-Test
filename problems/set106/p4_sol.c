#include <stdio.h>

int dr[8] = {-3, 3, 0, 0, -2, -2, 2, 2};
int dc[8] = {0, 0, -3, 3, -2, 2, -2, 2};

int main(void) {
    int n;
    scanf("%d", &n);
    char grid[30][32];
    for (int i = 0; i < n; i++) scanf("%30s", grid[i]);
    int sr, sc, tr, tc;
    scanf("%d %d %d %d", &sr, &sc, &tr, &tc);
    int dist[30][30];
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) dist[i][j] = -1;
    // 큐: 행과 열을 따로 담는 배열, 칸마다 한 번만 들어가요
    int qr[900], qc[900], head = 0, tail = 0;
    dist[sr - 1][sc - 1] = 0;
    qr[tail] = sr - 1;
    qc[tail] = sc - 1;
    tail++;
    while (head < tail) {
        int r = qr[head];
        int c = qc[head];
        head++;
        for (int d = 0; d < 8; d++) {  // 비행 8가지
            int nr = r + dr[d];
            int nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n) continue;
            if (grid[nr][nc] == '#' || dist[nr][nc] != -1) continue;
            dist[nr][nc] = dist[r][c] + 1;
            qr[tail] = nr;
            qc[tail] = nc;
            tail++;
        }
    }
    printf("%d\n", dist[tr - 1][tc - 1]);
    return 0;
}
