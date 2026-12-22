#include <stdio.h>
#include <stdlib.h>

int a[205];
int pre[205];      // 누적 합
int dp[205][205];  // dp[l][r]: l~r 더미를 하나로 만드는 최소 비용

int min(int x, int y) {
    return x < y ? x : y;
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) {
        scanf("%d", &a[i]);
        a[i + n] = a[i];  // 두 번 이어 붙여 원형 처리
    }
    for (int i = 1; i <= 2 * n; i++) pre[i] = pre[i - 1] + a[i];
    for (int len = 2; len <= n; len++) {
        for (int l = 1; l + len - 1 <= 2 * n; l++) {
            int r = l + len - 1;
            dp[l][r] = 1000000000;
            for (int k = l; k < r; k++) {
                int x = pre[k] - pre[l - 1];  // 왼쪽 더미 무게
                int y = pre[r] - pre[k];      // 오른쪽 더미 무게
                int cost = dp[l][k] + dp[k + 1][r] + x + y + abs(x - y);
                dp[l][r] = min(dp[l][r], cost);
            }
        }
    }
    int best = 1000000000;
    for (int l = 1; l <= n; l++) best = min(best, dp[l][l + n - 1]);
    printf("%d\n", best);
    return 0;
}
