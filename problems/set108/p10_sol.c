#include <stdio.h>

#define INF 1000000000
int n, m;
int cost[12][12];
int need[12];          // need[v]: v보다 먼저 들러야 하는 곳들의 비트
int dp[1 << 12][12];   // dp[들른 곳][지금 위치] = 최소 시간

int min(int x, int y) {
    return x < y ? x : y;
}

int main(void) {
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) scanf("%d", &cost[i][j]);
    }
    for (int i = 0; i < m; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        need[b - 1] |= 1 << (a - 1);
    }
    for (int mask = 0; mask < (1 << n); mask++) {
        for (int v = 0; v < n; v++) dp[mask][v] = INF;
    }
    dp[1][0] = 0;  // 물류 센터만 들른 상태
    for (int mask = 1; mask < (1 << n); mask++) {
        for (int u = 0; u < n; u++) {
            if (dp[mask][u] == INF) continue;
            for (int v = 1; v < n; v++) {
                if (mask & (1 << v) || cost[u][v] == 0) continue;
                if ((mask & need[v]) != need[v]) continue;  // 먼저 갈 곳이 남음
                int next = mask | (1 << v);
                dp[next][v] = min(dp[next][v], dp[mask][u] + cost[u][v]);
            }
        }
    }
    int best = INF;
    for (int u = 1; u < n; u++) {
        if (cost[u][0] == 0 || dp[(1 << n) - 1][u] == INF) continue;
        best = min(best, dp[(1 << n) - 1][u] + cost[u][0]);
    }
    if (best == INF) printf("-1\n");
    else printf("%d\n", best);
    return 0;
}
