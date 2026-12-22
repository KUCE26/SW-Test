#include <stdio.h>

int grid[105][105];
int dp[105][105];

int min(int x, int y) {
    return x < y ? x : y;
}

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) scanf("%d", &grid[i][j]);
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (i == 0 && j == 0) dp[i][j] = grid[i][j];
            else if (i == 0) dp[i][j] = dp[i][j - 1] + grid[i][j];  // 맨 윗줄은 왼쪽에서만
            else if (j == 0) dp[i][j] = dp[i - 1][j] + grid[i][j];  // 맨 왼쪽은 위에서만
            else dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + grid[i][j];
        }
    }
    printf("%d\n", dp[n - 1][m - 1]);
    return 0;
}
