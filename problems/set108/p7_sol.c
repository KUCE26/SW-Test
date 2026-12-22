#include <stdio.h>

int a[1005];
int dp[1005];  // dp[i]: i번 수를 마지막으로 고를 때의 최대 개수

int max(int x, int y) {
    return x > y ? x : y;
}

int main(void) {
    int n, d;
    scanf("%d %d", &n, &d);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int best = 0;
    for (int i = 0; i < n; i++) {
        dp[i] = 1;
        for (int j = 0; j < i; j++) {
            if (a[j] < a[i] && a[i] - a[j] <= d) dp[i] = max(dp[i], dp[j] + 1);
        }
        best = max(best, dp[i]);
    }
    printf("%d\n", best);
    return 0;
}
