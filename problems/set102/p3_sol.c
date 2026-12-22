#include <stdio.h>
#include <stdlib.h>

int main(void) {
    int n, t;
    int a[50];
    scanf("%d %d", &n, &t);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);

    int best = a[0] + a[1] + a[2];
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            for (int k = j + 1; k < n; k++) {
                int sum = a[i] + a[j] + a[k];
                int diff = abs(sum - t), old = abs(best - t);
                // 더 가깝거나, 똑같이 가까우면 작은 합
                if (diff < old || (diff == old && sum < best)) best = sum;
            }
        }
    }
    printf("%d\n", best);
    return 0;
}
