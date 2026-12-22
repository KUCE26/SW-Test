#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    //[query
    sort(a.begin(), a.end());          // 먼저 정렬
    while (q--) {
        int L, R;
        cin >> L >> R;
        auto from = lower_bound(a.begin(), a.end(), L); // L 이상
        auto to = upper_bound(a.begin(), a.end(), R);   // R 초과
        cout << to - from << "\n";     // L 이상 R 이하의 개수
    }
    //]
}
