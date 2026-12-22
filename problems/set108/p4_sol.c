#include <stdio.h>

int a[100005];

int max(int x, int y) {
    return x > y ? x : y;
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int cur = a[0];   // i번 날에서 끝나는 구간의 최대 합
    int best = a[0];  // 전부 음수일 수 있어 0이 아니라 첫 값으로 시작
    for (int i = 1; i < n; i++) {
        cur = max(cur + a[i], a[i]);  // 이어 붙이기 / 새로 시작
        best = max(best, cur);
    }
    printf("%d\n", best);
    return 0;
}
