#include <iostream>
using namespace std;

int parent[100001];

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

int main() {
    int n, q;
    cin >> n >> q;
    for (int i = 1; i <= n; i++) parent[i] = i;
    for (int i = 0; i < q; i++) {
        int type, a, b;
        cin >> type >> a >> b;
        int rootA = findRoot(a);
        int rootB = findRoot(b);
        if (type == 0) parent[rootA] = rootB;
        else cout << (rootA == rootB ? "YES" : "NO") << "\n";
    }
    return 0;
}
