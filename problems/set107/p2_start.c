#include <stdio.h>

int n, k;
int w[25];
int answer = 0;

void solve(int idx, int sum) {
    if (idx == n) {
        if (sum == k) answer++;
        return;
    }
    // ① 여기에 한 줄: idx 번 상자를 담고 다음 상자로
    solve(idx + 1, sum);  // 담지 않고 다음 상자로
}

int main(void) {
    scanf("%d %d", &n, &k);
    for (int i = 0; i < n; i++) scanf("%d", &w[i]);
    solve(0, 0);
    printf("%d\n", answer);
    return 0;
}
