#include <algorithm>
#include <iostream>
using namespace std;

int dp[2][1005];  // dp[버섯 사용 여부][무게 한도] = 최대 가치

int main() {
    int n, limit;
    cin >> n >> limit;
    for (int i = 0; i < n; i++) {
        int w, v;
        cin >> w >> v;
        int half = (w + 1) / 2;
        // 한 물건을 두 번 담지 않도록 큰 무게부터
        for (int c = limit; c >= half; c--) {
            dp[1][c] = max(dp[1][c], dp[0][c - half] + v);  // 이 물건에 버섯 사용
            if (c >= w) {
                dp[1][c] = max(dp[1][c], dp[1][c - w] + v);
                dp[0][c] = max(dp[0][c], dp[0][c - w] + v);
            }
        }
    }
    cout << max(dp[0][limit], dp[1][limit]) << "\n";
    return 0;
}
