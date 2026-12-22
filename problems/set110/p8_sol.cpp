#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, k;
    long long must;
    cin >> n >> k >> must;
    vector<long long> x(n);
    for (int i = 0; i < n; i++) cin >> x[i];
    sort(x.begin(), x.end());
    int q = lower_bound(x.begin(), x.end(), must) - x.begin();
    long long low = 1, high = x[n - 1] - x[0], answer = 0;
    while (low <= high) {
        long long gap = (low + high) / 2;
        int count = 1; // 필수 위치
        long long last = must;
        for (int i = q + 1; i < n; i++) { // 오른쪽으로 설치
            if (x[i] - last >= gap) {
                count++;
                last = x[i];
            }
        }
        last = must;
        for (int i = q - 1; i >= 0; i--) { // 왼쪽으로 설치
            if (last - x[i] >= gap) {
                count++;
                last = x[i];
            }
        }
        if (count >= k) {
            answer = gap;
            low = gap + 1;
        } else {
            high = gap - 1;
        }
    }
    cout << answer << "\n";
    return 0;
}
