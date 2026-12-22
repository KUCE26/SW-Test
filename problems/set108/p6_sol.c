#include <stdio.h>

int dp[2][1005];  // dp[압축 사용 여부][부피 한도] = 최대 가치

int max(int x, int y) {
    return x > y ? x : y;
}

int main(void) {
    int n, limit;
    scanf("%d %d", &n, &limit);
    for (int i = 0; i < n; i++) {
        int w, v;
        scanf("%d %d", &w, &v);
        int half = (w + 1) / 2;
        // 한 화물을 두 번 싣지 않도록 큰 부피부터
        for (int c = limit; c >= half; c--) {
            dp[1][c] = max(dp[1][c], dp[0][c - half] + v);  // 이 화물을 압축
            if (c >= w) {
                dp[1][c] = max(dp[1][c], dp[1][c - w] + v);
                dp[0][c] = max(dp[0][c], dp[0][c - w] + v);
            }
        }
    }
    printf("%d\n", max(dp[0][limit], dp[1][limit]));
    return 0;
}
