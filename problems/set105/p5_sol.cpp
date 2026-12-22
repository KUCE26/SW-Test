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
        if (grid[nr][nc] == '#' && !visited[nr][nc]) size += dfs(nr, nc);
    }
    return size;
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < n; i++) cin >> grid[i];
    int best = 0, count = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] != '#' || visited[i][j]) continue;
            int size = dfs(i, j);
            if (size > best) {
                best = size;
                count = 1;  // 최댓값이 바뀌면 다시 세기
            } else if (size == best) {
                count++;
            }
        }
    }
    cout << best << " " << count << "\n";
    return 0;
}
