#include <iostream>
#include <queue>
#include <string>
using namespace std;

int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};
int dist[30][30][6];  // 행, 열, 남은 도약 횟수

struct State {
    int r, c, left;
};

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    string grid[30];
    queue<State> q;
    for (int i = 0; i < n; i++) {
        cin >> grid[i];
        for (int j = 0; j < m; j++) {
            for (int e = 0; e <= k; e++) dist[i][j][e] = -1;
            if (grid[i][j] == 'S') {
                dist[i][j][k] = 0;
                q.push({i, j, k});
            }
        }
    }
    while (!q.empty()) {
        State cur = q.front();
        q.pop();
        int now = dist[cur.r][cur.c][cur.left];
        if (grid[cur.r][cur.c] == 'E') {
            cout << now << "\n";
            return 0;
        }
        for (int step = 1; step <= 2; step++) {  // 1: 걷기, 2: 도약
            if (step == 2 && cur.left == 0) continue;
            for (int d = 0; d < 4; d++) {
                int nr = cur.r + dr[d] * step;
                int nc = cur.c + dc[d] * step;
                if (nr < 0 || nr >= n || nc < 0 || nc >= m || grid[nr][nc] == '#') continue;
                int left = cur.left - (step - 1);
                if (grid[nr][nc] == 'C') left = k;  // 다시 가득
                if (dist[nr][nc][left] != -1) continue;
                dist[nr][nc][left] = now + 1;
                q.push({nr, nc, left});
            }
        }
    }
    cout << -1 << "\n";
    return 0;
}
