#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

struct Road {
    int a, b;
    long long cost;
};

int parent[1001];

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

bool cheaper(const Road& x, const Road& y) {
    return x.cost < y.cost;
}

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<Road> roads;
    for (int i = 1; i <= n; i++) {
        long long well;
        cin >> well;
        if (well >= 0) roads.push_back({0, i, well}); // 우물 = 0번(지하수)과 잇기
    }
    for (int i = 0; i < m; i++) {
        Road r;
        cin >> r.a >> r.b >> r.cost;
        roads.push_back(r);
    }
    for (int i = 0; i < k; i++) {
        int a, b;
        cin >> a >> b;
        roads.push_back({a, b, 0}); // 이미 놓인 수로는 공짜
    }
    for (int i = 0; i <= n; i++) parent[i] = i;
    sort(roads.begin(), roads.end(), cheaper);
    long long total = 0;
    int joined = 0;
    for (int i = 0; i < (int)roads.size(); i++) {
        int a = findRoot(roads[i].a);
        int b = findRoot(roads[i].b);
        if (a == b) continue;
        parent[a] = b;
        total += roads[i].cost;
        joined++;
    }
    if (joined == n) cout << total << "\n";
    else cout << -1 << "\n";
    return 0;
}
