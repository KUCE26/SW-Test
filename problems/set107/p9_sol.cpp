#include <algorithm>
#include <iostream>
using namespace std;

int n, m, s, f;
bool door[11][11];
bool twin[11][11];
int color[11];  // 0 은 아직 안 칠한 방

// v번 방에 색 c 를 칠해도 되는지 (이미 칠한 방들과만 비교)
bool canPaint(int v, int c) {
    for (int u = 1; u <= n; u++) {
        if (color[u] == 0 || u == v) continue;
        if (door[v][u] && color[u] == c) return false;
        if (twin[v][u] && color[u] != c) return false;
    }
    return true;
}

bool solve(int v, int k) {
    if (v > n) return true;
    if (color[v] != 0) return solve(v + 1, k);  // 이미 칠해진 방
    for (int c = 1; c <= k; c++) {
        if (!canPaint(v, c)) continue;
        color[v] = c;
        bool ok = solve(v + 1, k);
        color[v] = 0;
        if (ok) return true;
    }
    return false;
}

int main() {
    cin >> n >> m >> s >> f;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        door[a][b] = door[b][a] = true;
    }
    for (int i = 0; i < s; i++) {
        int a, b;
        cin >> a >> b;
        twin[a][b] = twin[b][a] = true;
    }
    int low = 1;
    for (int i = 0; i < f; i++) {
        int v, x;
        cin >> v >> x;
        color[v] = x;
        low = max(low, x);
    }
    // 처음부터 칠해진 방끼리 규칙을 어기면 불가능
    for (int v = 1; v <= n; v++) {
        if (color[v] != 0 && !canPaint(v, color[v])) {
            cout << -1 << "\n";
            return 0;
        }
    }
    for (int k = low; k <= n; k++) {
        if (solve(1, k)) {
            cout << k << "\n";
            return 0;
        }
    }
    cout << -1 << "\n";
    return 0;
}
