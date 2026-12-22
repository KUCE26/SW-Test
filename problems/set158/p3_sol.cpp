#include <algorithm>
#include <iostream>
#include <string>
#include <utility>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<string, int>> v(n);  // (이름, 키)
    for (auto& p : v) cin >> p.first >> p.second;

    sort(v.begin(), v.end(), [](const auto& a, const auto& b) {
        return a.second > b.second || (a.second == b.second && a.first < b.first);
    });
    for (const auto& p : v) cout << p.first << "\n";
    return 0;
}
