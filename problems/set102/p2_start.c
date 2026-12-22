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
            // ① 여기에 한 줄: i 번이 들어 있으면 sum 에 a[i] 를 더하세요
        }
        if (sum <= w && sum > best) best = sum;
    }
    printf("%d\n", best);
    return 0;
}
