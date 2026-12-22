#include <stdbool.h>
#include <stdio.h>

int n;
int cost[10][10];
bool used[10];
int best = 1000000;

void solve(int r, int sum) {
    if (sum >= best) return;  // 이미 더 나쁘면 그만
    if (r == n) {
        best = sum;
        return;
    }
    for (int c = 0; c < n; c++) {
        if (used[c] || cost[r][c] == -1) continue;  // 배정된 작업, 처리할 수 없는 작업 제외
        used[c] = true;
        solve(r + 1, sum + cost[r][c]);
        used[c] = false;
    }
}

int main(void) {
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) scanf("%d", &cost[i][j]);
    }
    solve(0, 0);
    if (best == 1000000) printf("-1\n");
    else printf("%d\n", best);
    return 0;
}
