#include <stdbool.h>
#include <stdio.h>

int a[16][16];

// (r, c)에서 시작하는 세로 h, 가로 w 구역에 겹치는 수가 없는지 검사
bool good(int r, int c, int h, int w) {
    bool seen[17] = {false};
    for (int i = r; i < r + h; i++) {
        for (int j = c; j < c + w; j++) {
            if (seen[a[i][j]]) return false;
            seen[a[i][j]] = true;
        }
    }
    return true;  // N칸에 겹침이 없으면 1..N이 모두 있어요
}

int main(void) {
    int h, w;
    scanf("%d %d", &h, &w);
    int n = h * w;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            scanf("%d", &a[i][j]);

    for (int i = 0; i < n; i++) {
        if (!good(i, 0, 1, n)) {
            printf("ROW %d\n", i + 1);
            return 0;
        }
    }
    for (int j = 0; j < n; j++) {
        if (!good(0, j, n, 1)) {
            printf("COL %d\n", j + 1);
            return 0;
        }
    }
    for (int b = 0; b < n; b++) {
        // 구역 줄에는 구역이 h개 있어요
        if (!good(b / h * h, b % h * w, h, w)) {
            printf("BOX %d\n", b + 1);
            return 0;
        }
    }
    printf("OK\n");
    return 0;
}
