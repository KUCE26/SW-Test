#include <stdbool.h>
#include <stdio.h>

int n;
int grid[30][30];
int id[30][30];       // 섬 번호 (0이면 없음)
int area[30 * 30 + 1];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int dfs(int r, int c, int num) {
    id[r][c] = num;
    int size = 1;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= n) continue;
        if (grid[nr][nc] == 1 && id[nr][nc] == 0) size += dfs(nr, nc, num);
    }
    return size;
}

int main(void) {
    scanf("%d", &n);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            scanf("%d", &grid[i][j]);
    int count = 0, biggest = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (grid[i][j] != 1 || id[i][j] != 0) continue;
            count++;
            area[count] = dfs(i, j, count);
            if (area[count] > biggest) biggest = area[count];
        }
    }
    int best = 0, br = 0, bc = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (grid[i][j] != 0) continue;
            int used[4], k = 0, total = 1;
            for (int d = 0; d < 4; d++) {
                int nr = i + dr[d];
                int nc = j + dc[d];
                if (nr < 0 || nr >= n || nc < 0 || nc >= n || id[nr][nc] == 0) continue;
                bool seen = false;  // 같은 섬은 한 번만
                for (int t = 0; t < k; t++)
                    if (used[t] == id[nr][nc]) seen = true;
                if (seen) continue;
                used[k++] = id[nr][nc];
                total += area[id[nr][nc]];
            }
            if (total < biggest) total = biggest;  // 떨어져 있는 큰 섬도 남아요
            if (total > best) {
                best = total;
                br = i + 1;
                bc = j + 1;
            }
        }
    }
    if (br == 0) best = biggest;
    printf("%d %d %d\n", best, br, bc);
    return 0;
}
