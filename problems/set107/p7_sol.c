#include <stdio.h>

int n, k;
int a[10];
int maxValue = -1000000000;
int minValue = 1000000000;

// total: 이미 끝난 항들의 합, term: 지금 곱해 가는 항
void solve(int idx, int total, int term, int used) {
    if (idx == n) {
        if (total + term > maxValue) maxValue = total + term;
        if (total + term < minValue) minValue = total + term;
        return;
    }
    solve(idx + 1, total + term, a[idx], used);
    solve(idx + 1, total + term, -a[idx], used);  // 빼기는 음수 항으로
    if (used < k) solve(idx + 1, total, term * a[idx], used + 1);
}

int main(void) {
    scanf("%d %d", &n, &k);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    solve(1, 0, a[0], 0);
    printf("%d %d\n", maxValue, minValue);
    return 0;
}
