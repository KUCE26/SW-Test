#include <stdio.h>

int dx[4] = {1, -1, 0, 0};
int dy[4] = {0, 0, 1, -1};

int main(void) {
    int n, m;
    int grid[20][20];
    int dist[20][20];
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &grid[i][j]);
            dist[i][j] = -1;
        }
    }
    // 큐: 행과 열을 따로 담는 배열, 칸마다 한 번만 들어가요
    int qx[400], qy[400], head = 0, tail = 0;
    dist[0][0] = 0;
    qx[tail] = 0;
    qy[tail] = 0;
    tail++;
    while (head < tail) {
        int x = qx[head], y = qy[head];
        head++;
        for (int d = 0; d < 4; d++) {
            int nx = x + dx[d];
            int ny = y + dy[d];
            if (nx < 0 || nx >= n || ny < 0 || ny >= m) continue;
            if (grid[nx][ny] == 1 || dist[nx][ny] != -1) continue;
            dist[nx][ny] = dist[x][y] + 1;
            qx[tail] = nx;
            qy[tail] = ny;
            tail++;
        }
    }
    printf("%d\n", dist[n - 1][m - 1]);
    return 0;
}
