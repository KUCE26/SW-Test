#include <iostream>
using namespace std;

int n, m, k;
int grid[30][30];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void paint(int r, int c, int old) {
    grid[r][c] = k;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (grid[nr][nc] == old) paint(nr, nc, old);
    }
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            cin >> grid[i][j];
    int r, c;
    cin >> r >> c >> k;
    paint(r - 1, c - 1, grid[r - 1][c - 1]);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) cout << grid[i][j] << " ";
        cout << "\n";
    }
    return 0;
}
