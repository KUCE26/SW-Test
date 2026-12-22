#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

int main() {
//[main
    int n;
    cin >> n;
    assert(n > 0);                      // 여기서는 항상 참이어야 한다
    vector<int> v(n);
    for (int& x : v) cin >> x;

    int best = v[0];
    for (int i = 1; i < n; i++) {
        cerr << "i=" << i << " best=" << best << "\n";  // 중간 확인
        if (v[i] > best) best = v[i];
    }
    cout << best << "\n";               // 답은 cout 으로
//]
    return 0;
}
