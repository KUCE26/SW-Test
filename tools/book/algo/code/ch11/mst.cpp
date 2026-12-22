#include <algorithm>
#include <iostream>
using namespace std;

struct Edge { int cost, a, b; };
bool cmp(const Edge &x, const Edge &y) { return x.cost < y.cost; }

int parent[1001];
Edge e[100000];

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < m; i++) cin >> e[i].a >> e[i].b >> e[i].cost;
    for (int v = 1; v <= n; v++) parent[v] = v;
    //[kruskal
    sort(e, e + m, cmp);              // 싼 간선부터
    long long total = 0;
    int used = 0;
    for (int i = 0; i < m; i++) {
        int a = findRoot(e[i].a), b = findRoot(e[i].b);
        if (a == b) continue;         // 고리가 생기므로 버린다
        parent[a] = b;
        total += e[i].cost;
        used++;
    }
    if (used == n - 1) cout << total << "\n";
    else cout << -1 << "\n";          // 다 이을 수 없다
    //]
}
