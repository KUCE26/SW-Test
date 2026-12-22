#include <stdio.h>

int main(void) {
    int n, w;
    int a[15];
    scanf("%d %d", &n, &w);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int best = 0;
    for (int mask = 0; mask < (1 << n); mask++) {  // 부분집합 하나가 mask 하나
        int sum = 0;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) sum += a[i];
        }
        if (sum <= w && sum > best) best = sum;
    }
    printf("%d\n", best);
    return 0;
}
