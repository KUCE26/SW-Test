#include <stdio.h>

int score[1005];
int dp[1005];

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) scanf("%d", &score[i]);
    dp[0] = 0;
    dp[1] = score[1];
    for (int i = 2; i <= n; i++) {
        dp[i] = (dp[i - 1] > dp[i - 2] ? dp[i - 1] : dp[i - 2]) + score[i];
    }
    printf("%d\n", dp[n]);
    return 0;
}
