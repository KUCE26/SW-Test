#include <stdio.h>

int a[10005];
int dp[10005];  // dp[i]: i번 설비까지 봤을 때의 최대

int max(int x, int y) {
    return x > y ? x : y;
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
    dp[1] = a[1];
    for (int i = 2; i <= n; i++) {
        dp[i] = max(dp[i - 1], dp[i - 2] + a[i]);  // 가동하지 않기 / 가동하기
    }
    printf("%d\n", dp[n]);
    return 0;
}
