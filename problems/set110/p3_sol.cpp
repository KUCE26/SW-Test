#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, q;
    cin >> n >> q;
    vector<int> value(n);
    for (int i = 0; i < n; i++) cin >> value[i];
    sort(value.begin(), value.end()); // 이분 탐색 전에 정렬
    for (int i = 0; i < q; i++) {
        int x;
        cin >> x;
        int first = lower_bound(value.begin(), value.end(), x) - value.begin();
        int last = upper_bound(value.begin(), value.end(), x) - value.begin();
        int count = last - first; // x 와 같은 값의 개수
        if (count == 0) cout << "0 -1\n";
        else cout << count << " " << first + 1 << "\n";
    }
    return 0;
}
