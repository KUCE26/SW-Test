#include <iostream>
#include <utility>
#include <vector>
using namespace std;

struct Item {
    int weight, value;
};

// mask 가 함께 실을 수 없는 쌍을 포함하는지 확인
bool conflict(int mask, const vector<pair<int, int>>& bad) {
    for (const auto& [a, b] : bad) {
        if ((mask & (1 << a)) && (mask & (1 << b))) return true;
    }
    return false;
}

int main() {
    int n, q, limit;
    cin >> n >> q >> limit;
    vector<Item> v(n);
    for (Item& it : v) cin >> it.weight >> it.value;
    vector<pair<int, int>> bad(q);
    for (auto& [a, b] : bad) {
        cin >> a >> b;
        a--;  // 0번부터로 바꿔요
        b--;
    }

    int bestValue = 0, bestWeight = 0, bestMask = 0;
    for (int mask = 1; mask < (1 << n); mask++) {
        if (conflict(mask, bad)) continue;
        int w = 0, val = 0;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) {
                w += v[i].weight;
                val += v[i].value;
            }
        }
        if (w > limit) continue;
        if (val > bestValue || (val == bestValue && w < bestWeight)) {
            bestValue = val;
            bestWeight = w;
            bestMask = mask;  // 작은 mask 가 먼저 남아요
        }
    }

    cout << bestValue << " " << bestWeight << "\n";
    if (bestMask == 0) cout << "none";
    for (int i = 0; i < n; i++)
        if (bestMask & (1 << i)) cout << i + 1 << " ";
    cout << "\n";
    return 0;
}
