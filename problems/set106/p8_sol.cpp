#include <iostream>
#include <queue>
#include <string>
#include <utility>
using namespace std;

int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int main() {
    int n, m;
    cin >> n >> m;
    string grid[30];
    int dist[30][30];
    pair<int, int> door[10][2];  // 숫자별 두 거울 위치
    int cnt[10] = {0};
    queue<pair<int, int>> q;
    int er = 0, ec = 0;
    for (int i = 0; i < n; i++) {
        cin >> grid[i];
        for (int j = 0; j < m; j++) {
            dist[i][j] = -1;
            char x = grid[i][j];
            if (x == 'S') {
                dist[i][j] = 0;
                q.push({i, j});
            }
            if (x == 'E') {
                er = i;
                ec = j;
            }
            if (x >= '1' && x <= '9') door[x - '0'][cnt[x - '0']++] = {i, j};
        }
    }
    while (!q.empty()) {
        int r = q.front().first;
        int c = q.front().second;
        q.pop();
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d];
            int nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (grid[nr][nc] == '#' || dist[nr][nc] != -1) continue;
            dist[nr][nc] = dist[r][c] + 1;
            q.push({nr, nc});
        }
        char x = grid[r][c];
        if (x >= '1' && x <= '9') {
            for (int k = 0; k < 2; k++) {  // 짝 거울로 건너가기
                int nr = door[x - '0'][k].first;
                int nc = door[x - '0'][k].second;
                if (dist[nr][nc] != -1) continue;
                dist[nr][nc] = dist[r][c] + 1;
                q.push({nr, nc});
            }
        }
    }
    cout << dist[er][ec] << "\n";
    return 0;
}
