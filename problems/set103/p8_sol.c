#include <stdio.h>

int main(void) {
    int n, q;
    int a[10][10];
    scanf("%d %d", &n, &q);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            scanf("%d", &a[i][j]);

    while (q--) {
        int r, c, len, d;
        scanf("%d %d %d %d", &r, &c, &len, &d);
        r--;
        c--;
        int old[10][10];  // 구역만 따로 복사
        for (int i = 0; i < len; i++)
            for (int j = 0; j < len; j++)
                old[i][j] = a[r + i][c + j];
        for (int i = 0; i < len; i++) {
            for (int j = 0; j < len; j++) {
                if (d == 1) a[r + i][c + j] = old[len - 1 - j][i];  // 시계 방향
                else a[r + i][c + j] = old[j][len - 1 - i];  // 반시계 방향
            }
        }
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (j > 0) printf(" ");
            printf("%d", a[i][j]);
        }
        printf("\n");
    }
    return 0;
}
