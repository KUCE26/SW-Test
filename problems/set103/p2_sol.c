#include <stdio.h>

int dr[4] = {-1, 0, 1, 0};
int dc[4] = {0, 1, 0, -1};

int main(void) {
    int n, m, r, c, d, k;
    scanf("%d %d %d %d %d %d", &n, &m, &r, &c, &d, &k);
    int step = 0;
    while (step < k) {
        int nr = r + dr[d], nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) break;
        r = nr;  // 안이면 실제로 이동
        c = nc;
        step++;
    }
    printf("%d %d %d\n", r, c, step);
    return 0;
}
