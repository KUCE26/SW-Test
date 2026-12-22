#include <algorithm>
#include <iostream>
using namespace std;

int dp[1000001], how[1000001];

int main() {
    int n;
    cin >> n;
    //[fill
    dp[1] = 0;                     // 1은 이미 1
    for (int x = 2; x <= n; x++) {
        dp[x] = dp[x - 1] + 1;     // 마지막 선택: 1 빼기
        how[x] = x - 1;
        if (x % 2 == 0 && dp[x / 2] + 1 < dp[x]) {
            dp[x] = dp[x / 2] + 1; // 2로 나누기가 더 낫다
            how[x] = x / 2;
        }
        if (x % 3 == 0 && dp[x / 3] + 1 < dp[x]) {
            dp[x] = dp[x / 3] + 1; // 3으로 나누기가 더 낫다
            how[x] = x / 3;
        }
    }
    //]
    cout << dp[n] << "\n";
    //[back
    for (int x = n; x > 1; x = how[x]) cout << x << " ";
    cout << 1 << "\n";
    //]
}
