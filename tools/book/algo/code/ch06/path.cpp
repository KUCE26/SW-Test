#include <algorithm>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

vector<int> edge[101];
int dist[101], from[101];

int main() {
    int n, m, s, t;
    cin >> n >> m >> s >> t;
    while (m--) {
        int a, b;
        cin >> a >> b;
        edge[a].push_back(b);
        edge[b].push_back(a);
    }
    for (int v = 1; v <= n; v++) dist[v] = -1;
    queue<int> q;
    dist[s] = 0;
    q.push(s);
    //[loop
    while (!q.empty()) {
        int now = q.front();
        q.pop();
        for (int next : edge[now]) {
            if (dist[next] != -1) continue;
            dist[next] = dist[now] + 1;
            from[next] = now;          // 누구를 거쳐 왔는지 기억
            q.push(next);
        }
    }
    //]
    if (dist[t] == -1) {
        cout << -1 << "\n";
        return 0;
    }
    //[back
    vector<int> path;
    for (int v = t; v != s; v = from[v]) path.push_back(v);
    path.push_back(s);
    reverse(path.begin(), path.end()); // 도착에서 거꾸로 모았으므로
    //]
    for (int v : path) cout << v << " ";
    cout << "\n";
}
