#include <stdbool.h>
#include <stdio.h>

int n;
int blocked[10][10];
bool col[10], diag1[20], diag2[20];
int answer = 0;

void solve(int r) {
    if (r == n) {
        answer++;
        return;
    }
    for (int c = 0; c < n; c++) {
        if (blocked[r][c] == 1) continue;
        if (col[c] || diag1[r + c] || diag2[r - c + n]) continue;  // 열과 두 대각선 검사
        col[c] = diag1[r + c] = diag2[r - c + n] = true;
        solve(r + 1);
        col[c] = diag1[r + c] = diag2[r - c + n] = false;  // 되돌리기
    }
}

int main(void) {
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) scanf("%d", &blocked[i][j]);
    }
    solve(0);
    printf("%d\n", answer);
    return 0;
}
