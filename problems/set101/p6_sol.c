#include <stdio.h>

int dr[4] = {0, 1, 0, -1};  // 오른쪽, 아래, 왼쪽, 위 (시계 방향)
int dc[4] = {1, 0, -1, 0};

int main(void) {
    int n, m, k;
    int a[20][20] = {0};  // 0 은 아직 안 채운 칸
    scanf("%d %d %d", &n, &m, &k);
    int r = 0, c = 0, d = 0;
    for (int i = 0; i < n * m; i++) {
        a[r][c] = i % k + 1;  // 1..K 반복
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m || a[nr][nc] != 0) {
            d = (d + 1) % 4;  // 막히면 오른쪽으로 회전
            nr = r + dr[d];
            nc = c + dc[d];
        }
        r = nr;
        c = nc;
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (j > 0) printf(" ");
            printf("%d", a[i][j]);
        }
        printf("\n");
    }
    return 0;
}
