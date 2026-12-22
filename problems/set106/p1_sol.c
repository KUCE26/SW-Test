#include <stdbool.h>
#include <stdio.h>

int grid[30][30];
int dist[30][30];
bool visited[30][30];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            scanf("%d", &grid[i][j]);
    int tr, tc;
    scanf("%d %d", &tr, &tc);
    // 큐: 행과 열을 따로 담는 배열, 칸마다 한 번만 들어가요
    int qr[900], qc[900], head = 0, tail = 0;
    visited[0][0] = true;
    qr[tail] = 0;
    qc[tail] = 0;
    tail++;
    while (head < tail) {
        int r = qr[head];
        int c = qc[head];
        head++;
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d];
            int nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (grid[nr][nc] == 1 || visited[nr][nc]) continue;
            visited[nr][nc] = true;
            dist[nr][nc] = dist[r][c] + 1;
            qr[tail] = nr;
            qc[tail] = nc;
            tail++;
        }
    }
    if (visited[tr - 1][tc - 1]) printf("%d\n", dist[tr - 1][tc - 1]);
    else printf("%d\n", -1);
    return 0;
}
