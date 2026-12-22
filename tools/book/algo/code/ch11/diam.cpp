#include <iostream>
#include <vector>
using namespace std;

vector<int> edge[10001];
int dist[10001];

//[dfs
void dfs(int v, int from) {
    for (int next : edge[v]) {
        if (next == from) continue;   // 온 길로는 안 돌아간다
        dist[next] = dist[v] + 1;
        dfs(next, v);
    }
}

// s 에서 가장 먼 정점
int farthest(int s, int n) {
    dist[s] = 0;
    dfs(s, 0);
    int best = s;
    for (int v = 1; v <= n; v++)
        if (dist[v] > dist[best]) best = v;
    return best;
}
//]

int main() {
    int n;
    cin >> n;
    for (int i = 1; i < n; i++) {
        int a, b;
        cin >> a >> b;
        edge[a].push_back(b);
        edge[b].push_back(a);
    }
    //[twice
    int u = farthest(1, n);       // 한쪽 끝
    int w = farthest(u, n);       // 반대쪽 끝
    cout << dist[w] << "\n";
    //]
}
