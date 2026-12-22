#include <stdbool.h>

int n, m;
int grid[100][100];
bool visited[100][100];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int dfs(int r, int c) {
    visited[r][c] = true;          // 들어오자마자 방문 표시
    int size = 1;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;  // 범위 먼저
        if (visited[nr][nc] || grid[nr][nc] == 0) continue;
        size += dfs(nr, nc);       // 이어서 탐색
    }
    return size;                   // 이 덩어리의 칸 수
}
