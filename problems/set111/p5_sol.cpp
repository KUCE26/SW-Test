#include <algorithm>
#include <iostream>
using namespace std;

int parent[100001];
int member[100001];

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

int main() {
    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        parent[i] = i;
        member[i] = 1;
    }
    int groups = n, biggest = 1;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        a = findRoot(a);
        b = findRoot(b);
        if (a == b) continue; // 이미 같은 그룹
        parent[a] = b;
        member[b] += member[a];
        biggest = max(biggest, member[b]);
        groups--;
    }
    cout << groups << " " << biggest << "\n";
    return 0;
}
