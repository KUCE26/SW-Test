#include <algorithm>
#include <iostream>
using namespace std;

int n, pre[501], dp[501][501];

int main() {
    cin >> n;
    for (int i = 1; i <= n; i++) {
        int x;
        cin >> x;
        pre[i] = pre[i - 1] + x;       // 누적합
    }
    //[fill
    for (int len = 2; len <= n; len++)         // 짧은 구간부터
        for (int l = 1; l + len - 1 <= n; l++) {
            int r = l + len - 1;
            dp[l][r] = 1000000000;
            for (int k = l; k < r; k++)        // 마지막에 나눈 곳
                dp[l][r] = min(dp[l][r], dp[l][k] + dp[k + 1][r]);
            dp[l][r] += pre[r] - pre[l - 1];   // 마지막 합치기
        }
    //]
    cout << dp[1][n] << "\n";
    for (int l = 1; l <= n; l++) {
        for (int r = 1; r <= n; r++) cout << dp[l][r] << " ";
        cout << "\n";
    }
}
