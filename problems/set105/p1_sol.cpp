#include <iostream>
using namespace std;

int n, m;
bool adj[101][101];
bool visited[101];

void dfs(int v) {
    visited[v] = true;
    cout << v << " ";
    for (int next = 1; next <= n; next++) {
        if (adj[v][next] && !visited[next]) {
            dfs(next);
        }
    }
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a][b] = true;
        adj[b][a] = true;
    }
    dfs(1);
    cout << "\n";
    return 0;
}
