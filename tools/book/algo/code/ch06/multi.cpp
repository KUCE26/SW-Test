#include <iostream>
#include <queue>
#include <string>
using namespace std;

int n, m, dist[100][100];
string grid[100];
int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};

int main() {
    cin >> n >> m;
    //[start
    queue<pair<int, int>> q;
    for (int r = 0; r < n; r++) {
        cin >> grid[r];
        for (int c = 0; c < m; c++) {
            dist[r][c] = -1;
            if (grid[r][c] == 'W') {   // 샘마다 거리 0으로 모두 넣음
                dist[r][c] = 0;
                q.push({r, c});
            }
        }
    }
    //]
    int last = 0;
    while (!q.empty()) {
        int r = q.front().first, c = q.front().second;
        q.pop();
        last = dist[r][c];             // 마지막에 꺼낸 칸이 가장 멀다
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (grid[nr][nc] == '#' || dist[nr][nc] != -1) continue;
            dist[nr][nc] = dist[r][c] + 1;
            q.push({nr, nc});
        }
    }
    cout << last << "\n";
}
