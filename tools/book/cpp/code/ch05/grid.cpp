#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

//[fn
int total(const vector<vector<int>>& g) {   // 복사 없이 읽기
    int sum = 0;
    for (const vector<int>& row : g)
        for (int x : row) sum += x;
    return sum;
}

void bump(vector<vector<int>>& g, int r, int c) {   // 바꾸기
    g[r][c]++;
}
//]

int main() {
    //[make
    int n, m;
    cin >> n >> m;
    vector<vector<int>> g(n, vector<int>(m, 0));   // n행 m열
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) cin >> g[r][c];
    //]
    //[use
    cout << g.size() << " " << g[0].size() << "\n";
    bump(g, 0, 0);
    cout << total(g) << "\n";
    fill(g[0].begin(), g[0].end(), -1);            // 첫 행을 -1 로
    cout << total(g) << "\n";
    //]
    return 0;
}
