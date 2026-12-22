#include <algorithm>
#include <functional>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> v(n);
    for (int& x : v) cin >> x;

    sort(v.begin(), v.end());  // 작은 것부터
    for (int x : v) cout << x << " ";
    cout << "\n";

    sort(v.begin(), v.end(), greater<int>());  // 큰 것부터
    for (int x : v) cout << x << " ";
    cout << "\n";
    return 0;
}
