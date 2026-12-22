#include <iostream>
using namespace std;

int n, m;
bool adj[101][101];
bool visited[101];

void dfs(int v) {
    visited[v] = true;
    for (int next = 1; next <= n; next++)
        if (adj[v][next] && !visited[next]) dfs(next);
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a][b] = true;  // 한쪽 방향만
    }
    int s, k;
    cin >> s >> k;
    dfs(s);  // 한 번만 탐색
    for (int i = 0; i < k; i++) {
        int t;
        cin >> t;
        cout << (visited[t] ? 'Y' : 'N');
    }
    cout << "\n";
    return 0;
}
