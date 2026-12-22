#include <iostream>
#include <vector>
using namespace std;

// 밭 안이면 물 1 더하기
void pour(vector<vector<int>>& g, int r, int c) {
    int n = g.size(), m = g[0].size();
    if (r < 0 || r >= n || c < 0 || c >= m) return;
    g[r][c]++;
}

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<int>> g(n, vector<int>(m, 0));

    for (int i = 0; i < k; i++) {
        int r, c, d;
        cin >> r >> c >> d;
        r--;                          // 0번부터로
        c--;
        pour(g, r, c);                // 가운데는 한 번만
        for (int s = 1; s <= d; s++) {
            pour(g, r - s, c);
            pour(g, r + s, c);
            pour(g, r, c - s);
            pour(g, r, c + s);
        }
    }

    int best = 0, count = 0, br = 0, bc = 0, dry = 0;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) {
            if (g[r][c] == 0) dry++;
            if (g[r][c] > best) {     // 더 클 때만 위치 갱신
                best = g[r][c];
                count = 1;
                br = r;
                bc = c;
            } else if (g[r][c] == best) {
                count++;
            }
        }
    }

    cout << best << " " << count << "\n";
    cout << br + 1 << " " << bc + 1 << "\n";
    cout << dry << "\n";
    return 0;
}
