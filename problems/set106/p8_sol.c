#include <stdio.h>

int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    char grid[30][32];
    int dist[30][30];
    int gateR[10][2], gateC[10][2];  // 숫자별 두 장치의 위치
    int cnt[10] = {0};
    // 큐: 행과 열을 따로 담는 배열, 칸마다 한 번만 들어가요
    int qr[900], qc[900], head = 0, tail = 0;
    int er = 0, ec = 0;
    for (int i = 0; i < n; i++) {
        scanf("%30s", grid[i]);
        for (int j = 0; j < m; j++) {
            dist[i][j] = -1;
            char x = grid[i][j];
            if (x == 'S') {
                dist[i][j] = 0;
                qr[tail] = i;
                qc[tail] = j;
                tail++;
            }
            if (x == 'E') {
                er = i;
                ec = j;
            }
            if (x >= '1' && x <= '9') {
                int g = x - '0';
                gateR[g][cnt[g]] = i;
                gateC[g][cnt[g]] = j;
                cnt[g]++;
            }
        }
    }
    while (head < tail) {
        int r = qr[head];
        int c = qc[head];
        head++;
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d];
            int nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (grid[nr][nc] == '#' || dist[nr][nc] != -1) continue;
            dist[nr][nc] = dist[r][c] + 1;
            qr[tail] = nr;
            qc[tail] = nc;
            tail++;
        }
        char x = grid[r][c];
        if (x >= '1' && x <= '9') {
            for (int k = 0; k < 2; k++) {  // 짝 장치로 이동
                int nr = gateR[x - '0'][k];
                int nc = gateC[x - '0'][k];
                if (dist[nr][nc] != -1) continue;
                dist[nr][nc] = dist[r][c] + 1;
                qr[tail] = nr;
                qc[tail] = nc;
                tail++;
            }
        }
    }
    printf("%d\n", dist[er][ec]);
    return 0;
}
