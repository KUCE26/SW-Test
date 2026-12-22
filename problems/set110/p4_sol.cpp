#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, q;
    cin >> n >> q;
    vector<long long> sum(n + 1, 0); // sum[i] = 1번부터 i번까지의 합
    for (int i = 1; i <= n; i++) {
        long long value;
        cin >> value;
        sum[i] = sum[i - 1] + value;
    }
    for (int i = 0; i < q; i++) {
        int left, right;
        cin >> left >> right;
        cout << sum[right] - sum[left - 1] << "\n"; // 앞부분 빼기
    }
    return 0;
}
