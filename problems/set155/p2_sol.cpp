#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> g(n, vector<int>(m, 0));
    for (vector<int>& row : g)
        for (int& x : row) cin >> x;

    for (const vector<int>& row : g) {
        int best = row[0];            // 첫 칸으로 시작
        for (int x : row)
            if (x > best) best = x;
        cout << best << "\n";
    }
    return 0;
}
