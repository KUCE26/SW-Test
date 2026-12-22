#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;

//[dist
int dist(const pair<int, int>& p) {
    return abs(p.first) + abs(p.second);
}
//]

int main() {
    int n;
    cin >> n;
    vector<pair<int, int>> v(n);
    for (auto& [r, c] : v) cin >> r >> c;

//[main
    pair<int, int> best = v[0];
    for (const auto& p : v) {
        if (dist(p) > dist(best)) best = p;          // 더 멀면
        else if (dist(p) == dist(best) && p < best) best = p;
    }
    cout << best.first << " " << best.second << " ";
    cout << dist(best) << "\n";
//]
    return 0;
}
