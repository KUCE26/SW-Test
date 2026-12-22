#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
//[main
    int n, a, b;
    cin >> n >> a >> b;
    vector<int> v(n);
    for (int& x : v) cin >> x;

    sort(v.begin(), v.end());
    auto lo = lower_bound(v.begin(), v.end(), a);  // a 이상 첫 칸
    auto hi = upper_bound(v.begin(), v.end(), b);  // b 초과 첫 칸
    cout << hi - lo << "\n";
//]
    return 0;
}
