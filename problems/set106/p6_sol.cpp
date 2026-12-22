#include <iostream>
#include <queue>
#include <string>
#include <utility>
using namespace std;

int n, m;
string grid[50];
int dist[2][50][50];
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

void bfs(char type, int k) {
    queue<pair<int, int>> q;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            dist[k][i][j] = -1;
            if (grid[i][j] == type) {  // 모든 충전소에서 동시에 출발
                dist[k][i][j] = 0;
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
            if (grid[nr][nc] == '#' || dist[k][nr][nc] != -1) continue;
            dist[k][nr][nc] = dist[k][r][c] + 1;
            q.push({nr, nc});
        }
    }
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < n; i++) cin >> grid[i];
    bfs('A', 0);
    bfs('B', 1);
    int onlyA = 0, onlyB = 0, both = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            int a = dist[0][i][j], b = dist[1][i][j];
            if (a == -1 && b == -1) continue;
            if (b == -1 || (a != -1 && a < b)) onlyA++;
            else if (a == -1 || b < a) onlyB++;
            else both++;
        }
    }
    cout << onlyA << " " << onlyB << " " << both << "\n";
    return 0;
}
