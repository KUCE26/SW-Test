#include <cstdlib>
#include <iostream>
#include <string>
#include <tuple>
#include <vector>
using namespace std;

struct Pos {
    int r, c;
};

int dist(const Pos& a, const Pos& b) {
    return abs(a.r - b.r) + abs(a.c - b.c);
}

int main() {
    int n, m, k;
    Pos now;
    cin >> n >> m >> k >> now.r >> now.c;
    vector<string> g(n);
    for (string& row : g) cin >> row;

    int total = 0;
    for (int t = 0; t < k; t++) {
        bool found = false;
        tuple<int, int, int, int> best;  // 작을수록 앞서요
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < m; c++) {
                if (g[r][c] == '0') continue;
                Pos p = {r, c};
                int value = g[r][c] - '0';
                tuple<int, int, int, int> key = {-value, dist(now, p), r, c};
                if (!found || key < best) {
                    best = key;
                    found = true;
                }
            }
        }
        if (!found) break;
        auto [v, d, r, c] = best;
        total += d;
        now = {r, c};
        g[r][c] = '0';  // 수거한 상자는 없애요
        cout << r << " " << c << "\n";
    }
    cout << total << "\n";
    return 0;
}
