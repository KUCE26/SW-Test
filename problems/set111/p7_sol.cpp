#include <iostream>
#include <utility>
#include <vector>
using namespace std;

vector<pair<int, long long>> edge[10001];
long long dist[10001];

void dfs(int node, int from) {
    for (int i = 0; i < (int)edge[node].size(); i++) {
        int next = edge[node][i].first;
        if (next == from) continue; // 되돌아가지 않기
        dist[next] = dist[node] + edge[node][i].second;
        dfs(next, node);
    }
}

int farthest(int start, int n) {
    dist[start] = 0;
    dfs(start, 0);
    int best = start;
    for (int i = 1; i <= n; i++) {
        if (dist[i] > dist[best]) best = i;
    }
    return best;
}

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n - 1; i++) {
        int a, b;
        long long w;
        cin >> a >> b >> w;
        edge[a].push_back({b, w});
        edge[b].push_back({a, w});
    }
    int one = farthest(1, n);   // 한쪽 끝
    int two = farthest(one, n); // 반대쪽 끝
    cout << dist[two] << "\n";
    return 0;
}
