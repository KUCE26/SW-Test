#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>
using namespace std;

typedef pair<long long, int> P;       // (거리, 정점)
vector<pair<int, int>> edge[10001];   // (이웃, 비용)
long long dist[10001];

//[dij
void dijkstra(int start, int n) {
    for (int v = 1; v <= n; v++) dist[v] = -1;   // -1: 아직 모름
    priority_queue<P, vector<P>, greater<P>> pq;
    dist[start] = 0;
    pq.push({0, start});
    while (!pq.empty()) {
        long long d = pq.top().first;
        int now = pq.top().second;
        pq.pop();
        if (d > dist[now]) continue;             // 옛 기록은 버린다
        for (auto &e : edge[now]) {
            int next = e.first;
            long long nd = d + e.second;
            if (dist[next] != -1 && dist[next] <= nd) continue;
            dist[next] = nd;                     // 더 짧은 길 발견
            pq.push({nd, next});
        }
    }
}
//]

int main() {
    int n, m;
    cin >> n >> m;
    while (m--) {
        int a, b, c;
        cin >> a >> b >> c;
        edge[a].push_back({b, c});
        edge[b].push_back({a, c});
    }
    dijkstra(1, n);
    for (int v = 1; v <= n; v++) cout << dist[v] << " ";
    cout << "\n";
}
