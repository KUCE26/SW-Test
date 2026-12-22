#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

//[check
int total(const vector<int>& a) {
    int s = 0;
    for (int x : a) s += x;
    return s;
}
//]

int main() {
    int n, t;
    cin >> n >> t;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    int before = total(a);
    //[delta
    for (int s = 1; s <= t; s++) {
        vector<int> diff(n, 0);              // 변화량, 매초 0
        for (int i = 0; i < n; i++) {
            if (a[i] < 2) continue;          // 옛 값으로 판단
            if (i > 0)     diff[i - 1]++, diff[i]--;
            if (i + 1 < n) diff[i + 1]++, diff[i]--;
        }
        for (int i = 0; i < n; i++) a[i] += diff[i];   // 한꺼번에
        for (int x : a) cout << x << " ";
        cout << "\n";
        assert(total(a) == before);          // 모래는 안 사라진다
    }
    //]
}
