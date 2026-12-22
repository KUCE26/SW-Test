#include <stdbool.h>
#include <stdio.h>

int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int main(void) {
    int n, m, k, len;
    char a[10][12];
    scanf("%d %d %d %d", &n, &m, &k, &len);
    int pr[12], pc[12], p = 0;  // 설치 지점의 위치
    for (int i = 0; i < n; i++) {
        scanf("%10s", a[i]);
        for (int j = 0; j < m; j++) {
            if (a[i][j] == 'o') {
                pr[p] = i;
                pc[p] = j;
                p++;
            }
        }
    }
    int best = 0;
    for (int mask = 0; mask < (1 << p); mask++) {
        int used = 0;
        bool lit[10][10] = {{false}};  // 경우마다 새로 시작
        for (int i = 0; i < p; i++) {
            if (!(mask & (1 << i))) continue;
            used++;
            lit[pr[i]][pc[i]] = true;
            for (int d = 0; d < 4; d++) {
                for (int t = 1; t <= len; t++) {
                    int r = pr[i] + dr[d] * t, c = pc[i] + dc[d] * t;
                    if (r < 0 || r >= n || c < 0 || c >= m || a[r][c] == '#') break;  // 빛이 막힘
                    lit[r][c] = true;
                }
            }
        }
        if (used != k) continue;  // 정확히 k개인 경우만
        int count = 0;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (lit[i][j]) count++;
        if (count > best) best = count;
    }
    printf("%d\n", best);
    return 0;
}
