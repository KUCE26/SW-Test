#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>
using namespace std;

int dx[4] = {1, -1, 0, 0};
int dy[4] = {0, 0, 1, -1};

int main() {
    int n, m;
    cin >> n >> m;
    int height[100][100];
    int cost[100][100];
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> height[i][j];
            cost[i][j] = -1;
        }
    }
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    cost[0][0] = 0;
    pq.push({0, 0}); // (비용, 칸 번호)
    while (!pq.empty()) {
        int d = pq.top().first;
        int x = pq.top().second / m;
        int y = pq.top().second % m;
        pq.pop();
        if (d > cost[x][y]) continue;
        for (int dir = 0; dir < 4; dir++) {
            int nx = x + dx[dir];
            int ny = y + dy[dir];
            if (nx < 0 || nx >= n || ny < 0 || ny >= m) continue;
            int step = 1;
            if (height[nx][ny] > height[x][y]) step += height[nx][ny] - height[x][y]; // 오르막
            if (cost[nx][ny] == -1 || d + step < cost[nx][ny]) {
                cost[nx][ny] = d + step;
                pq.push({d + step, nx * m + ny});
            }
        }
    }
    cout << cost[n - 1][m - 1] << "\n";
    return 0;
}
