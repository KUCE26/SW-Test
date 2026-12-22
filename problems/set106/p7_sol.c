#include <stdio.h>

int dr[4] = {1, 0, 0, -1};
int dc[4] = {0, -1, 1, 0};
char name[4] = {'D', 'L', 'R', 'U'};

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    char grid[30][32];
    int dist[30][30];
    int sr = 0, sc = 0;
    // 큐: 행과 열을 따로 담는 배열, 칸마다 한 번만 들어가요
    int qr[900], qc[900], head = 0, tail = 0;
    for (int i = 0; i < n; i++) {
        scanf("%30s", grid[i]);
        for (int j = 0; j < m; j++) {
            dist[i][j] = -1;
            if (grid[i][j] == 'S') {
                sr = i;
                sc = j;
            }
            if (grid[i][j] == 'E') {  // 거꾸로: 도착 칸에서 출발
                dist[i][j] = 0;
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
            if (grid[nr][nc] == '#' || dist[nr][nc] != -1) continue;
            dist[nr][nc] = dist[r][c] + 1;
            qr[tail] = nr;
            qc[tail] = nc;
            tail++;
        }
    }
    if (dist[sr][sc] == -1) {
        printf("-1\n");
        return 0;
    }
    printf("%d\n", dist[sr][sc]);
    int r = sr, c = sc;
    while (dist[r][c] > 0) {
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d];
            int nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (dist[nr][nc] != dist[r][c] - 1) continue;
            printf("%c", name[d]);  // 앞선 글자부터 확인
            r = nr;
            c = nc;
            break;
        }
    }
    printf("\n");
    return 0;
}
