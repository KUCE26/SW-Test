#include <iostream>
using namespace std;

int main() {
    int n, q;
    int parent[1001];
    cin >> n >> q;
    for (int i = 2; i <= n; i++) cin >> parent[i];
    for (int i = 0; i < q; i++) {
        int x;
        cin >> x;
        int depth = 0;
        while (x != 1) {
            x = parent[x];
            depth++;
        }
        cout << depth << "\n";
    }
    return 0;
}
