#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

int dp[1001][1001];

int main() {
    string a, b;
    cin >> a >> b;
    int n = a.size(), m = b.size();
    //[fill
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) {
            if (a[i - 1] == b[j - 1])          // 끝 글자가 같다
                dp[i][j] = dp[i - 1][j - 1] + 1;
            else                               // 한쪽 끝을 버린다
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
        }
    //]
    cout << dp[n][m] << "\n";
    for (int i = 0; i <= n; i++) {
        for (int j = 0; j <= m; j++) cout << dp[i][j] << " ";
        cout << "\n";
    }
}
