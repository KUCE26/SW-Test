#include <algorithm>
#include <iostream>
using namespace std;

int grid[105][105];
int dp[105][105];

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) cin >> grid[i][j];
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (i == 0 && j == 0) dp[i][j] = grid[i][j];
            else if (i == 0) dp[i][j] = dp[i][j - 1] + grid[i][j];  // 맨 윗줄은 왼쪽에서만
            else if (j == 0) dp[i][j] = dp[i - 1][j] + grid[i][j];  // 맨 왼쪽은 위에서만
            else dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + grid[i][j];
        }
    }
    cout << dp[n - 1][m - 1] << "\n";
    return 0;
}
