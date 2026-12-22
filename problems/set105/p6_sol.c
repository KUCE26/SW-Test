#include <stdbool.h>
#include <stdio.h>

int n, m, total, ways;
int grid[5][5];
bool visited[5][5];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void dfs(int r, int c, int got) {
    if (grid[r][c] == 2) got++;
    if (r == n - 1 && c == m - 1) {
        if (got == total) ways++;  // 점검 지점을 모두 지난 경로만
        return;
    }
    visited[r][c] = true;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (grid[nr][nc] == 1 || visited[nr][nc]) continue;
        dfs(nr, nc, got);
    }
    visited[r][c] = false;  // 돌아올 때 표시 되돌리기
}

int main(void) {
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            scanf("%d", &grid[i][j]);
            if (grid[i][j] == 2) total++;
        }
    }
    dfs(0, 0, 0);
    printf("%d\n", ways);
    return 0;
}
