#include <iostream>
using namespace std;

long long memo[91];
long long slowCalls, memoCalls;

//[slow
long long slow(int n) {        // 2 x n 판을 채우는 방법 수
    slowCalls++;
    if (n <= 1) return 1;
    return slow(n - 1) + slow(n - 2);
}
//]

//[memo
long long fast(int n) {
    memoCalls++;
    if (n <= 1) return 1;
    if (memo[n] != 0) return memo[n];      // 이미 푼 문제
    return memo[n] = fast(n - 1) + fast(n - 2);
}
//]

int main() {
    int n;
    cin >> n;
    long long a = slow(n), b = fast(n);
    //[table
    long long dp[91];
    dp[0] = dp[1] = 1;                     // 처음 값
    for (int i = 2; i <= n; i++)           // 작은 것부터
        dp[i] = dp[i - 1] + dp[i - 2];     // 점화식
    //]
    cout << a << " " << slowCalls << "\n";
    cout << b << " " << memoCalls << "\n";
    cout << dp[n] << "\n";
}
