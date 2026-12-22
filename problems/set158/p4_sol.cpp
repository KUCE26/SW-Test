#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> v(n);
    for (int& x : v) cin >> x;

    sort(v.begin(), v.end());  // 같은 수가 이웃하게
    v.erase(unique(v.begin(), v.end()), v.end());

    cout << v.size() << "\n";
    for (int x : v) cout << x << " ";
    cout << "\n";
    return 0;
}
