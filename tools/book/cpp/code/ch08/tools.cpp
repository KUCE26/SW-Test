#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

int main() {
//[find
    vector<int> v = {4, 9, 2, 4, 9};
    auto it = max_element(v.begin(), v.end());  // 가장 큰 칸
    cout << *it << " " << it - v.begin() << "\n";   // 9 1
    cout << *min_element(v.begin(), v.end()) << "\n";  // 2
    cout << count(v.begin(), v.end(), 9) << "\n";      // 2
    if (find(v.begin(), v.end(), 7) == v.end()) {
        cout << "no 7\n";                              // 없으면 end
    }
//]
//[sum
    cout << accumulate(v.begin(), v.end(), 0) << "\n";  // 28
    vector<int> big = {2000000000, 2000000000};
    cout << accumulate(big.begin(), big.end(), 0LL) << "\n";
    reverse(v.begin(), v.end());
    for (int x : v) cout << x << " ";                  // 9 4 2 9 4
    cout << "\n";
//]
//[uniq
    sort(v.begin(), v.end());                     // 2 4 4 9 9
    v.erase(unique(v.begin(), v.end()), v.end()); // 중복 지우기
    for (int x : v) cout << x << " ";             // 2 4 9
    cout << "\n";
//]
    return 0;
}
