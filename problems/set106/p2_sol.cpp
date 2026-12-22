#include <iostream>
#include <queue>
using namespace std;

bool adj[101][101];
int dist[101];

int main() {
    int n, m, s;
    cin >> n >> m >> s;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a][b] = true;
        adj[b][a] = true;
    }
    for (int i = 1; i <= n; i++) dist[i] = -1;
    queue<int> q;
    dist[s] = 0;
    q.push(s);
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        for (int next = 1; next <= n; next++) {
            if (!adj[v][next] || dist[next] != -1) continue;
            dist[next] = dist[v] + 1;
            q.push(next);
        }
    }
    for (int i = 1; i <= n; i++) cout << dist[i] << " ";
    cout << "\n";
    return 0;
}
