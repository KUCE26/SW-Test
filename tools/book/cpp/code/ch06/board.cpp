#include <iostream>
#include <string>
#include <vector>
using namespace std;

int main() {
//[read
    int n, m;
    cin >> n >> m;
    vector<string> g(n);          // 문자열 n개
    for (int r = 0; r < n; r++) {
        cin >> g[r];              // 한 행이 문자열 하나
    }
//]
//[use
    int wall = 0;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) {
            if (g[r][c] == '#') wall++;
            if (g[r][c] == 'S') g[r][c] = '.';
        }
    }
    cout << wall << "\n";
    for (const string& row : g) cout << row << "\n";
//]
    return 0;
}
