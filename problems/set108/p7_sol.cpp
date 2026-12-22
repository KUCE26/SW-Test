#include <algorithm>
#include <iostream>
using namespace std;

int h[1005];
int dp[1005];  // dp[i]: i번 버섯에서 끝나는 가장 긴 줄

int main() {
    int n, d;
    cin >> n >> d;
    for (int i = 0; i < n; i++) cin >> h[i];
    int best = 0;
    for (int i = 0; i < n; i++) {
        dp[i] = 1;
        for (int j = 0; j < i; j++) {
            if (h[j] < h[i] && h[i] - h[j] <= d) dp[i] = max(dp[i], dp[j] + 1);
        }
        best = max(best, dp[i]);
    }
    cout << best << "\n";
    return 0;
}
