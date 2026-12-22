#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<vector<int>> board(n, vector<int>(m, 0));
    for (int i = 0; i < k; i++) {
        int r, c;
        cin >> r >> c;
        board.at(r).at(c)++;    // at 은 범위 밖이면 멈춰요
    }
    for (const vector<int>& row : board) {
        for (int x : row) cout << x << " ";
        cout << "\n";
    }
    return 0;
}
