#include <iostream>
using namespace std;

int n, m;
int path[10];
int found = 0;

void solve(int depth) {
    if (depth == m) {
        for (int i = 0; i < m; i++) {
            if (i > 0) cout << " ";
            cout << path[i];
        }
        cout << "\n";
        found++;
        return;
    }
    for (int c = 1; c <= n; c++) {
        if (depth > 0 && path[depth - 1] == c) continue;  // 바로 앞 화단과 같은 색은 건너뜀
        path[depth] = c;  // 다음 색을 넣으면 덮어써져요
        solve(depth + 1);
    }
}

int main() {
    cin >> n >> m;
    solve(0);
    if (found == 0) cout << -1 << "\n";
    return 0;
}
