#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> v(n);
    for (int& x : v) cin >> x;

    cout << accumulate(v.begin(), v.end(), 0) << "\n";  // 합

    auto it = max_element(v.begin(), v.end());  // 첫 번째 최댓값
    cout << *it << " " << it - v.begin() + 1 << "\n";

    cout << count(v.begin(), v.end(), 0) << "\n";  // 0의 개수
    return 0;
}
