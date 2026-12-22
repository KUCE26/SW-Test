#include <stdio.h>

int main(void) {
    int n;
    int dp[35];
    scanf("%d", &n);
    dp[0] = 1;
    dp[1] = 1;
    dp[2] = 2;
    for (int i = 3; i <= n; i++) {
        // ① 여기에 한 줄: dp[i] 구하기
    }
    printf("%d\n", dp[n]);
    return 0;
}
