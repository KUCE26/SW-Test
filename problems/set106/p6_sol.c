#include <stdio.h>

int n, m;
char grid[50][52];
int dist[2][50][50];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void bfs(char type, int k) {
    // 큐: 행과 열을 따로 담는 배열, 칸마다 한 번만 들어가요
    int qr[2500], qc[2500], head = 0, tail = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            dist[k][i][j] = -1;
            if (grid[i][j] == type) {  // 모든 충전소에서 동시에 출발
                dist[k][i][j] = 0;
                qr[tail] = i;
                qc[tail] = j;
                tail++;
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
            if (grid[nr][nc] == '#' || dist[k][nr][nc] != -1) continue;
            dist[k][nr][nc] = dist[k][r][c] + 1;
            qr[tail] = nr;
            qc[tail] = nc;
            tail++;
        }
    }
}

int main(void) {
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) scanf("%50s", grid[i]);
    bfs('A', 0);
    bfs('B', 1);
    int onlyA = 0, onlyB = 0, both = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            int a = dist[0][i][j], b = dist[1][i][j];
            if (a == -1 && b == -1) continue;
            if (b == -1 || (a != -1 && a < b)) onlyA++;
            else if (a == -1 || b < a) onlyB++;
            else both++;
        }
    }
    printf("%d %d %d\n", onlyA, onlyB, both);
    return 0;
}
