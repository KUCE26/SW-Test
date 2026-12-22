#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    long long need, k;
    cin >> n >> need >> k;
    vector<long long> h(n);
    long long high = 0;
    for (int i = 0; i < n; i++) {
        cin >> h[i];
        high = max(high, h[i]);
    }
    long long low = 0, answer = -1;
    while (low <= high) {
        long long mid = (low + high) / 2;
        long long total = 0;
        for (int i = 0; i < n; i++) {
            if (h[i] - mid >= k) total += h[i] - mid; // 짧은 조각은 버림
        }
        if (total >= need) {
            answer = mid; // 가능하면 더 높여 보기
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    cout << answer << "\n";
    return 0;
}
