#include <iostream>
#include <queue>
using namespace std;

bool adj[101][101];
int dist[101];

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a][b] = true;
        adj[b][a] = true;
    }
    for (int i = 1; i <= n; i++) dist[i] = -1;
    queue<int> q;
    dist[1] = 0;
    q.push(1);
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        for (int next = 1; next <= n; next++) {
            if (!adj[v][next] || dist[next] != -1) continue;
            dist[next] = dist[v] + 1;
            q.push(next);
        }
    }
    int far = 0, count = 0, lost = 0;
    for (int i = 1; i <= n; i++) {
        if (dist[i] == -1) lost++;
        else if (dist[i] > far) {
            far = dist[i];
            count = 1;
        } else if (dist[i] == far) {
            count++;
        }
    }
    cout << far << " " << count << " " << lost << "\n";
    return 0;
}
