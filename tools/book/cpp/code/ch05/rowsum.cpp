#include <iostream>
#include <vector>
using namespace std;

int main() {
    //[main
    int n, m;
    cin >> n >> m;
    vector<vector<int>> g(n, vector<int>(m));
    for (auto& row : g)
        for (int& x : row) cin >> x;

    vector<int> col(m, 0);             // 열마다의 합
    for (int r = 0; r < n; r++) {
        int sum = 0;                   // 행의 합
        for (int c = 0; c < m; c++) {
            sum += g[r][c];
            col[c] += g[r][c];
        }
        cout << sum << " ";
    }
    cout << "\n";
    for (int x : col) cout << x << " ";
    cout << "\n";
    //]
    return 0;
}
