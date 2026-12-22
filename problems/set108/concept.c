#include <stdio.h>

int a[1005];
int dp[1005];   // dp[i]: i번까지 봤을 때의 답 (뜻을 먼저 정해요)

int max(int x, int y) {
    return x > y ? x : y;
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
    dp[0] = 0;       // 가장 작은 경우는 직접
    dp[1] = a[1];
    for (int i = 2; i <= n; i++) {
        // 마지막 선택을 나눠 보고 그중 좋은 것
        dp[i] = max(dp[i - 1], dp[i - 2] + a[i]);
    }
    printf("%d\n", dp[n]);
    return 0;
}
