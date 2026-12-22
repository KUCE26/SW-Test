#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>
using namespace std;

int n, m, cost[100][100], dist[100][100];
int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};

int main() {
    cin >> n >> m;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) {
            cin >> cost[r][c];
            dist[r][c] = -1;
        }
    //[loop
    typedef pair<int, int> P;                 // (비용 합, 칸 번호)
    priority_queue<P, vector<P>, greater<P>> pq;
    dist[0][0] = cost[0][0];
    pq.push({dist[0][0], 0});
    while (!pq.empty()) {
        int d = pq.top().first, id = pq.top().second;
        pq.pop();
        int r = id / m, c = id % m;           // 번호를 좌표로
        if (d > dist[r][c]) continue;
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            int nd = d + cost[nr][nc];        // 들어가는 칸의 비용
            if (dist[nr][nc] != -1 && dist[nr][nc] <= nd) continue;
            dist[nr][nc] = nd;
            pq.push({nd, nr * m + nc});
        }
    }
    //]
    cout << dist[n - 1][m - 1] << "\n";
}
