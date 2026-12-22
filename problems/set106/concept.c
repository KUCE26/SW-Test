int dist[100][100];                 // -1이면 아직 안 간 칸
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++) dist[i][j] = -1;
int qr[10000], qc[10000], head = 0, tail = 0;  // 배열로 만든 큐
dist[sr][sc] = 0;
qr[tail] = sr;
qc[tail] = sc;
tail++;
while (head < tail) {
    int r = qr[head];
    int c = qc[head];
    head++;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (grid[nr][nc] == 1 || dist[nr][nc] != -1) continue;
        dist[nr][nc] = dist[r][c] + 1;   // 넣을 때 표시
        qr[tail] = nr;
        qc[tail] = nc;
        tail++;
    }
}
