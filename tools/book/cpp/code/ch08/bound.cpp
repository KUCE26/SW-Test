#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
//[main
    vector<int> v = {2, 4, 4, 4, 7, 9};   // 정렬되어 있어야 한다
    int lo = lower_bound(v.begin(), v.end(), 4) - v.begin();
    int hi = upper_bound(v.begin(), v.end(), 4) - v.begin();
    cout << lo << " " << hi << "\n";      // 1 4
    cout << hi - lo << "\n";              // 4 의 개수 3
    int p = lower_bound(v.begin(), v.end(), 5) - v.begin();
    cout << p << " " << v[p] << "\n";     // 4 7
//]
    return 0;
}
