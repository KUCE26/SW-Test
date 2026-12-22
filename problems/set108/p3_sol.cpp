#include <algorithm>
#include <iostream>
using namespace std;

int a[10005];
int dp[10005];  // dp[i]: i번 설비까지 봤을 때의 최대

int main() {
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> a[i];
    dp[1] = a[1];
    for (int i = 2; i <= n; i++) {
        dp[i] = max(dp[i - 1], dp[i - 2] + a[i]);  // 가동하지 않기 / 가동하기
    }
    cout << dp[n] << "\n";
    return 0;
}
