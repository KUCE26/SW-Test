#include <iostream>
#include <queue>
#include <string>
using namespace std;

struct State { int r, c, used; };      // used: 벽을 부순 횟수(0 또는 1)

int n, m, dist[100][100][2];
string grid[100];
int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};

int main() {
    cin >> n >> m;
    for (int r = 0; r < n; r++) {
        cin >> grid[r];
        for (int c = 0; c < m; c++) dist[r][c][0] = dist[r][c][1] = -1;
    }
    queue<State> q;
    dist[0][0][0] = 0;
    q.push({0, 0, 0});
    int answer = -1;
    //[loop
    while (!q.empty()) {
        State s = q.front();
        q.pop();
        if (s.r == n - 1 && s.c == m - 1) {
            answer = dist[s.r][s.c][s.used];
            break;                     // 처음 도착한 때가 가장 빠르다
        }
        for (int d = 0; d < 4; d++) {
            int nr = s.r + dr[d], nc = s.c + dc[d], nu = s.used;
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (grid[nr][nc] == '#') nu++;           // 벽이면 부순다
            if (nu > 1 || dist[nr][nc][nu] != -1) continue;
            dist[nr][nc][nu] = dist[s.r][s.c][s.used] + 1;
            q.push({nr, nc, nu});
        }
    }
    //]
    cout << answer << "\n";
}
