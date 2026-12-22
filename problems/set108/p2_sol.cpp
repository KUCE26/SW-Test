#include <algorithm>
#include <iostream>
using namespace std;

int score[1005];
int dp[1005];

int main() {
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> score[i];
    dp[0] = 0;
    dp[1] = score[1];
    for (int i = 2; i <= n; i++) {
        dp[i] = max(dp[i - 1], dp[i - 2]) + score[i];
    }
    cout << dp[n] << "\n";
    return 0;
}
