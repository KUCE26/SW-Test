#include <iostream>
#include <queue>
#include <string>
using namespace std;

int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

struct State {
    int r, c, has;
};

int main() {
    int n, m, t;
    cin >> n >> m >> t;
    string grid[30];
    int water[30][30];  // 물이 닿는 시각
    int dist[30][30][2];
    queue<State> wq, q;
    for (int i = 0; i < n; i++) {
        cin >> grid[i];
        for (int j = 0; j < m; j++) {
            water[i][j] = 1000000;
            dist[i][j][0] = dist[i][j][1] = -1;
            if (grid[i][j] == '*') {
                water[i][j] = 0;
                wq.push({i, j, 0});
            }
            if (grid[i][j] == 'S') {
                dist[i][j][0] = 0;
                q.push({i, j, 0});
            }
        }
    }
    while (!wq.empty()) {  // 물 먼저
        State cur = wq.front();
        wq.pop();
        for (int d = 0; d < 4; d++) {
            int nr = cur.r + dr[d];
            int nc = cur.c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m || grid[nr][nc] == '#') continue;
            if (water[nr][nc] != 1000000) continue;
            water[nr][nc] = water[cur.r][cur.c] + t;
            wq.push({nr, nc, 0});
        }
    }
    while (!q.empty()) {
        State cur = q.front();
        q.pop();
        int now = dist[cur.r][cur.c][cur.has];
        if (cur.has == 1 && grid[cur.r][cur.c] == 'E') {
            cout << now << "\n";
            return 0;
        }
        for (int d = 0; d < 4; d++) {
            int nr = cur.r + dr[d];
            int nc = cur.c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m || grid[nr][nc] == '#') continue;
            if (now + 1 >= water[nr][nc]) continue;  // 잠기기 전에만
            int has = cur.has;
            if (grid[nr][nc] == 'P') has = 1;
            if (dist[nr][nc][has] != -1) continue;
            dist[nr][nc][has] = now + 1;
            q.push({nr, nc, has});
        }
    }
    cout << -1 << "\n";
    return 0;
}
