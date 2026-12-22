#include <functional>
#include <iostream>
#include <queue>
#include <utility>
#include <vector>
using namespace std;

int n;
vector<pair<int, int>> edge[10001];

long long shortest(int start, int goal) {
    vector<long long> dist(n + 1, -1);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    dist[start] = 0;
    pq.push({0, start});
    while (!pq.empty()) {
        long long d = pq.top().first;
        int now = pq.top().second;
        pq.pop();
        if (d > dist[now]) continue; // 옛 기록
        for (int i = 0; i < (int)edge[now].size(); i++) {
            int next = edge[now][i].first;
            long long nd = d + edge[now][i].second;
            if (dist[next] == -1 || nd < dist[next]) {
                dist[next] = nd;
                pq.push({nd, next});
            }
        }
    }
    return dist[goal];
}

int main() {
    int m, depot, store;
    cin >> n >> m >> depot >> store;
    for (int i = 0; i < m; i++) {
        int a, b, c;
        cin >> a >> b >> c;
        edge[a].push_back({b, c}); // 한 방향
    }
    long long go = shortest(depot, store);
    long long back = shortest(store, depot);
    if (go == -1 || back == -1) cout << -1 << "\n";
    else cout << go + back << "\n";
    return 0;
}
