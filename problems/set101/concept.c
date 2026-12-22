int a[100][100];
int dr[4] = {-1, 0, 1, 0};  // 위, 오른쪽, 아래, 왼쪽
int dc[4] = {0, 1, 0, -1};

scanf("%d %d", &n, &m);
for (int r = 0; r < n; r++)
    for (int c = 0; c < m; c++)
        scanf("%d", &a[r][c]);

for (int r = 0; r < n; r++) {
    for (int c = 0; c < m; c++) {
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;  // 격자 밖
            // a[nr][nc] 를 사용
        }
    }
}
