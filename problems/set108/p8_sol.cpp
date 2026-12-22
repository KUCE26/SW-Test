#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

int dp[1005][1005];  // dp[i][j]: A의 앞 i글자, B의 앞 j글자로 얻는 최대 점수

int main() {
    string a, b;
    cin >> a >> b;
    int n = a.size();
    int m = b.size();
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);  // 한쪽 글자를 버림
            if (a[i - 1] == b[j - 1]) {
                char c = a[i - 1];
                int point = 1;
                if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') point = 3;
                dp[i][j] = max(dp[i][j], dp[i - 1][j - 1] + point);
            }
        }
    }
    cout << dp[n][m] << "\n";
    return 0;
}
