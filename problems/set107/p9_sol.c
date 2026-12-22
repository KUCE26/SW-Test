#include <stdbool.h>
#include <stdio.h>

int n, m, s, f;
bool interfere[11][11];
bool shared[11][11];
int channel[11];  // 0 은 아직 배정하지 않은 기지국

// v번 기지국에 채널 c 를 배정해도 되는지 (이미 배정한 기지국과만 비교)
bool canAssign(int v, int c) {
    for (int u = 1; u <= n; u++) {
        if (channel[u] == 0 || u == v) continue;
        if (interfere[v][u] && channel[u] == c) return false;
        if (shared[v][u] && channel[u] != c) return false;
    }
    return true;
}

bool solve(int v, int k) {
    if (v > n) return true;
    if (channel[v] != 0) return solve(v + 1, k);  // 이미 정해진 기지국
    for (int c = 1; c <= k; c++) {
        if (!canAssign(v, c)) continue;
        channel[v] = c;
        bool ok = solve(v + 1, k);
        channel[v] = 0;
        if (ok) return true;
    }
    return false;
}

int main(void) {
    scanf("%d %d %d %d", &n, &m, &s, &f);
    for (int i = 0; i < m; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        interfere[a][b] = interfere[b][a] = true;
    }
    for (int i = 0; i < s; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        shared[a][b] = shared[b][a] = true;
    }
    int low = 1;
    for (int i = 0; i < f; i++) {
        int v, x;
        scanf("%d %d", &v, &x);
        channel[v] = x;
        if (x > low) low = x;
    }
    // 처음부터 정해진 기지국끼리 규칙을 어기면 불가능
    for (int v = 1; v <= n; v++) {
        if (channel[v] != 0 && !canAssign(v, channel[v])) {
            printf("-1\n");
            return 0;
        }
    }
    for (int k = low; k <= n; k++) {
        if (solve(1, k)) {
            printf("%d\n", k);
            return 0;
        }
    }
    printf("-1\n");
    return 0;
}
