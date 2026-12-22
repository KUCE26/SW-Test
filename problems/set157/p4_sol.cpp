#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<pair<int, int>> v(n);
    for (auto& [r, c] : v) cin >> r >> c;

    pair<int, int> best = v[0];
    for (const auto& p : v) {
        int d = abs(p.first) + abs(p.second);
        int bd = abs(best.first) + abs(best.second);
        // 더 멀거나, 같은 거리에서 (r, c) 가 앞서면 바꿔요
        if (d > bd || (d == bd && p < best)) best = p;
    }
    cout << best.first << " " << best.second << " ";
    cout << abs(best.first) + abs(best.second) << "\n";
    return 0;
}
