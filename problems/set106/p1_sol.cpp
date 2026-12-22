#include <iostream>
#include <queue>
#include <utility>
using namespace std;

int grid[30][30];
int dist[30][30];
bool visited[30][30];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            cin >> grid[i][j];
    int tr, tc;
    cin >> tr >> tc;
    queue<pair<int, int>> q;
    visited[0][0] = true;
    q.push({0, 0});
    while (!q.empty()) {
        int r = q.front().first;
        int c = q.front().second;
        q.pop();
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d];
            int nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (grid[nr][nc] == 1 || visited[nr][nc]) continue;
            visited[nr][nc] = true;
            dist[nr][nc] = dist[r][c] + 1;
            q.push({nr, nc});
        }
    }
    if (visited[tr - 1][tc - 1]) cout << dist[tr - 1][tc - 1] << "\n";
    else cout << -1 << "\n";
    return 0;
}
