#include <stdio.h>

int main(void) {
    int n;
    int dp[35];
    scanf("%d", &n);
    dp[0] = 1;
    dp[1] = 1;
    dp[2] = 2;
    for (int i = 3; i <= n; i++) {
        dp[i] = dp[i - 1] + dp[i - 2] + dp[i - 3];
    }
    printf("%d\n", dp[n]);
    return 0;
}
