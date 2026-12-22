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
        // ① 여기에 한 줄: 더 좋은 쪽에서 이동해 dp[i] 구하기
    }
    printf("%d\n", dp[n]);
    return 0;
}
