#include <stdio.h>

int main(void) {
    int n, m, rowCost, colCost;
    int a[10][20];
    scanf("%d %d %d %d", &n, &m, &rowCost, &colCost);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            scanf("%d", &a[i][j]);

    int best = -1000000;
    for (int mask = 0; mask < (1 << n); mask++) {  // 반전할 행을 먼저 정해요
        int score = 0;
        for (int i = 0; i < n; i++)
            if (mask & (1 << i)) score -= rowCost;
        for (int j = 0; j < m; j++) {
            int sum = 0;
            for (int i = 0; i < n; i++) {
                if (mask & (1 << i)) sum -= a[i][j];
                else sum += a[i][j];
            }
            int flip = -sum - colCost;
            score += sum > flip ? sum : flip;  // 열마다 따로 더 좋은 쪽
        }
        if (score > best) best = score;
    }
    printf("%d\n", best);
    return 0;
}
