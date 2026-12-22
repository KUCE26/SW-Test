#include <iostream>
using namespace std;

int n;
int path[10];
bool used[10];

void solve(int depth) {
    if (depth == n) {
        for (int i = 0; i < n; i++) {
            if (i > 0) cout << " ";
            cout << path[i];
        }
        cout << "\n";
        return;
    }
    for (int i = 1; i <= n; i++) {
        if (used[i]) continue;
        used[i] = true;
        path[depth] = i;
        solve(depth + 1);
        used[i] = false;
    }
}

int main() {
    cin >> n;
    solve(0);
    return 0;
}
