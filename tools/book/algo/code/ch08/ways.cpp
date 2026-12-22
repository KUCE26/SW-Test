#include <iostream>
#include <string>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    string g[30];
    for (int r = 0; r < n; r++) cin >> g[r];
    //[fill
    long long dp[30][30] = {};
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) {
            if (g[r][c] == '#') continue;      // 벽은 0가지
            if (r == 0 && c == 0) {
                dp[r][c] = 1;                  // 출발 칸
                continue;
            }
            if (r > 0) dp[r][c] += dp[r - 1][c];   // 위에서
            if (c > 0) dp[r][c] += dp[r][c - 1];   // 왼쪽에서
        }
    cout << dp[n - 1][m - 1] << "\n";
    //]
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) cout << dp[r][c] << " ";
        cout << "\n";
    }
}
