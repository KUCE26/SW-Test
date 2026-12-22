#include <stdio.h>

int dr[4] = {-1, 0, 1, 0};
int dc[4] = {0, 1, 0, -1};

int main(void) {
    int n, k, t;
    scanf("%d %d %d", &n, &k, &t);
    int r[50], c[50], w[50], d[50];
    for (int i = 0; i < k; i++) {
        scanf("%d %d %d %d", &r[i], &c[i], &w[i], &d[i]);
        r[i]--;
        c[i]--;
    }
    while (t--) {
        int weight[20][20] = {0};  // 이번 초에 새로 만드는 격자
        int dirSum[20][20] = {0};
        for (int i = 0; i < k; i++) {
            int nr = r[i] + dr[d[i]], nc = c[i] + dc[d[i]];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n) {
                d[i] = (d[i] + 2) % 4;  // 정반대 방향
                nr = r[i] + dr[d[i]];
                nc = c[i] + dc[d[i]];
            }
            weight[nr][nc] += w[i];
            dirSum[nr][nc] += d[i];
        }
        k = 0;  // 격자에 남은 것만 다시 목록으로
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (weight[i][j] == 0) continue;
                r[k] = i;
                c[k] = j;
                w[k] = weight[i][j];
                d[k] = dirSum[i][j] % 4;
                k++;
            }
        }
    }
    int heavy = 0;
    for (int i = 0; i < k; i++) {
        if (w[i] > heavy) heavy = w[i];
    }
    printf("%d %d\n", k, heavy);
    return 0;
}
