#include <stdio.h>

int n, m, k;
int grid[30][30];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void paint(int r, int c, int old) {
    // ① 지금 칸을 새 색 k 로 칠하세요
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (grid[nr][nc] == old) paint(nr, nc, old);
    }
}

int main(void) {
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            scanf("%d", &grid[i][j]);
    int r, c;
    scanf("%d %d %d", &r, &c, &k);
    paint(r - 1, c - 1, grid[r - 1][c - 1]);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) printf("%d ", grid[i][j]);
        printf("\n");
    }
    return 0;
}
