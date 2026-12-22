#include <iostream>
#include <queue>
#include <string>
using namespace std;

//[decl
int n, m;
string grid[100];
int dist[100][100];            // -1 이면 아직 안 간 칸
int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};
//]

//[bfs
void bfs(int sr, int sc) {
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) dist[r][c] = -1;
    queue<pair<int, int>> q;
    dist[sr][sc] = 0;          // ① 시작점 표시
    q.push({sr, sc});          // ② 시작점 넣기
    while (!q.empty()) {
        int r = q.front().first, c = q.front().second;
        q.pop();
        for (int d = 0; d < 4; d++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (grid[nr][nc] == '#' || dist[nr][nc] != -1) continue;
            dist[nr][nc] = dist[r][c] + 1;   // ③ 넣을 때 표시
            q.push({nr, nc});
        }
    }
}
//]

//[main
int main() {
    cin >> n >> m;
    for (int r = 0; r < n; r++) cin >> grid[r];
    bfs(0, 0);
    cout << dist[n - 1][m - 1] << "\n";
}
//]
