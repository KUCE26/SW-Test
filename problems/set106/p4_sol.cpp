#include <iostream>
#include <queue>
#include <string>
#include <utility>
using namespace std;

int dr[8] = {-3, 3, 0, 0, -2, -2, 2, 2};
int dc[8] = {0, 0, -3, 3, -2, 2, -2, 2};

int main() {
    int n;
    cin >> n;
    string grid[30];
    for (int i = 0; i < n; i++) cin >> grid[i];
    int sr, sc, tr, tc;
    cin >> sr >> sc >> tr >> tc;
    int dist[30][30];
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++) dist[i][j] = -1;
    queue<pair<int, int>> q;
    dist[sr - 1][sc - 1] = 0;
    q.push({sr - 1, sc - 1});
    while (!q.empty()) {
        int r = q.front().first;
        int c = q.front().second;
        q.pop();
        for (int d = 0; d < 8; d++) {  // 점프 8가지
            int nr = r + dr[d];
            int nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n) continue;
            if (grid[nr][nc] == '#' || dist[nr][nc] != -1) continue;
            dist[nr][nc] = dist[r][c] + 1;
            q.push({nr, nc});
        }
    }
    cout << dist[tr - 1][tc - 1] << "\n";
    return 0;
}
