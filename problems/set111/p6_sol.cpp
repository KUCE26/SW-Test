#include <iostream>
using namespace std;

int parent[1001];

int depthOf(int x) {
    int depth = 0;
    while (x != 1) {
        x = parent[x];
        depth++;
    }
    return depth;
}

int main() {
    int n, q;
    cin >> n >> q;
    for (int i = 2; i <= n; i++) cin >> parent[i];
    for (int i = 0; i < q; i++) {
        int a, b;
        cin >> a >> b;
        int depthA = depthOf(a), depthB = depthOf(b);
        int steps = 0;
        while (depthA > depthB) { // 깊은 쪽 먼저 올려 높이 맞춤
            a = parent[a];
            depthA--;
            steps++;
        }
        while (depthB > depthA) {
            b = parent[b];
            depthB--;
            steps++;
        }
        while (a != b) {
            a = parent[a];
            b = parent[b];
            steps += 2;
        }
        cout << a << " " << steps << "\n";
    }
    return 0;
}
