#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

struct Line {
    int a, b;
    long long cost;
};

int parent[1001];

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

bool cheaper(const Line& x, const Line& y) {
    return x.cost < y.cost;
}

int main() {
    int n, m, k;
    cin >> n >> m >> k;
    vector<Line> lines;
    for (int i = 1; i <= n; i++) {
        long long generator;
        cin >> generator;
        if (generator >= 0) lines.push_back({0, i, generator}); // 발전기 = 0번(전력원)과 잇기
    }
    for (int i = 0; i < m; i++) {
        Line r;
        cin >> r.a >> r.b >> r.cost;
        lines.push_back(r);
    }
    for (int i = 0; i < k; i++) {
        int a, b;
        cin >> a >> b;
        lines.push_back({a, b, 0}); // 이미 놓인 송전선은 비용 0
    }
    for (int i = 0; i <= n; i++) parent[i] = i;
    sort(lines.begin(), lines.end(), cheaper);
    long long total = 0;
    int joined = 0;
    for (int i = 0; i < (int)lines.size(); i++) {
        int a = findRoot(lines[i].a);
        int b = findRoot(lines[i].b);
        if (a == b) continue;
        parent[a] = b;
        total += lines[i].cost;
        joined++;
    }
    if (joined == n) cout << total << "\n";
    else cout << -1 << "\n";
    return 0;
}
