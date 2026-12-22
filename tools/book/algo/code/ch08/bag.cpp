#include <algorithm>
#include <iostream>
using namespace std;

int n, limit, w[100], v[100];

int main() {
    cin >> n >> limit;
    for (int i = 0; i < n; i++) cin >> w[i] >> v[i];
    //[fill
    int dp[1001] = {};             // dp[x]: 무게 x 이하의 최대 가치
    for (int i = 0; i < n; i++)
        for (int x = limit; x >= w[i]; x--)    // 큰 무게부터
            dp[x] = max(dp[x], dp[x - w[i]] + v[i]);
    cout << dp[limit] << "\n";
    //]
}
