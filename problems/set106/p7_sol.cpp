#include <iostream>
#include <queue>
#include <string>
#include <utility>
using namespace std;

int dr[4] = {1, 0, 0, -1};
int dc[4] = {0, -1, 1, 0};
char name[4] = {'D', 'L', 'R', 'U'};

int main() {
    int n, m;
    cin >> n >> m;
    string grid[30];
    int dist[30][30];
    int sr = 0, sc = 0;
    queue<pair<int, int>> q;
    for (int i = 0; i < n; i++) {
        cin >> grid[i];
        for (int j = 0; j < m; j++) {
            dist[i][j] = -1;
            if (grid[i][j] == 'S') {
                sr = i;
                sc = j;
            }
            if (grid[i][j] == 'E') {  // 거꾸로: 도착 칸에서 출발
                dist[i][j] = 0;
                q.push({i, j});
            }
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
    }
    if (dist[sr][sc] == -1) {
        cout << -1 << "\n";
        return 0;
    }
    cout << dist[sr][sc] << "\n";
    int r = sr, c = sc;
    while (dist[r][c] > 0) {
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d];
            int nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (dist[nr][nc] != dist[r][c] - 1) continue;
            cout << name[d];  // 앞선 글자부터 확인
            r = nr;
            c = nc;
            break;
        }
    }
    cout << "\n";
    return 0;
}
