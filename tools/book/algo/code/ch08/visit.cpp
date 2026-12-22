#include <algorithm>
#include <iostream>
using namespace std;

int n, cost[15][15], dp[1 << 15][15];
const int INF = 1000000000;

int main() {
    cin >> n;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) cin >> cost[i][j];
    //[fill
    for (int s = 0; s < (1 << n); s++)
        for (int v = 0; v < n; v++) dp[s][v] = INF;
    dp[1][0] = 0;                  // 0번만 들렀고 0번에 있다
    for (int s = 1; s < (1 << n); s++)
        for (int v = 0; v < n; v++) {
            if (dp[s][v] == INF) continue;
            for (int u = 0; u < n; u++) {
                if (s & (1 << u)) continue;    // 이미 들렀다
                int t = s | (1 << u);
                dp[t][u] = min(dp[t][u], dp[s][v] + cost[v][u]);
            }
        }
    //]
    int best = INF;
    for (int v = 0; v < n; v++) best = min(best, dp[(1 << n) - 1][v]);
    cout << best << "\n";
}
