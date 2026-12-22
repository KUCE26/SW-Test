#include <stdio.h>

int main(void) {
    int n, w, s;
    int weight[15], capacity[15];
    scanf("%d %d %d", &n, &w, &s);
    for (int i = 0; i < n; i++) scanf("%d %d", &weight[i], &capacity[i]);

    int count = 0;
    for (int mask = 1; mask < (1 << n); mask++) {  // 1부터: 빈 조합 제외
        int ws = 0, ss = 0;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) {
                ws += weight[i];
                ss += capacity[i];
            }
        }
        if (ws <= w && ss >= s) count++;  // 두 조건을 모두 만족
    }
    printf("%d\n", count);
    return 0;
}
