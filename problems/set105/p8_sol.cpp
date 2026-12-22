#include <iostream>
#include <string>
using namespace std;

int n, m;
string grid[50];
bool visited[50][50];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int dfs(int r, int c) {
    visited[r][c] = true;
    int size = 1;
    for (int d = 0; d < 4; d++) {
        int nr = r + dr[d];
        int nc = c + dc[d];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (grid[nr][nc] == '.' && !visited[nr][nc]) size += dfs(nr, nc);
    }
    return size;
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < n; i++) cin >> grid[i];
    for (int i = 0; i < n; i++) {  // 가장자리에서 먼저 지우기
        for (int j = 0; j < m; j++) {
            bool edge = (i == 0 || i == n - 1 || j == 0 || j == m - 1);
            if (edge && grid[i][j] == '.' && !visited[i][j]) dfs(i, j);
        }
    }
    int count = 0, cells = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] != '.' || visited[i][j]) continue;
            count++;
            cells += dfs(i, j);
        }
    }
    cout << count << " " << cells << "\n";
    return 0;
}
