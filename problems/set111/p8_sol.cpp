#include <iostream>
using namespace std;

int parent[100001];
int member[100001];
long long capacity[100001];

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

int main() {
    int n, q, limit;
    cin >> n >> q >> limit;
    for (int i = 1; i <= n; i++) {
        cin >> capacity[i];
        parent[i] = i;
        member[i] = 1;
    }
    for (int i = 0; i < q; i++) {
        int type;
        cin >> type;
        if (type == 1) {
            int a, b;
            cin >> a >> b;
            a = findRoot(a);
            b = findRoot(b);
            if (a == b || member[a] + member[b] > limit) continue; // 최대 서버 수를 넘으면 거절
            parent[a] = b;
            member[b] += member[a];
            capacity[b] += capacity[a];
        } else {
            int a;
            cin >> a;
            a = findRoot(a);
            cout << member[a] << " " << capacity[a] << "\n";
        }
    }
    return 0;
}
