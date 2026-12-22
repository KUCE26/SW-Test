#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);
    long long sum = 0;
    int mx = 0, mn = 0;
    for (int i = 0; i < n; i++) {
        int x;
        scanf("%d", &x);
        sum += x;
        if (i == 0 || x > mx) mx = x;
        if (i == 0 || x < mn) mn = x;
    }
    printf("합계: %lld 최댓값: %d 최솟값: %d\n", sum, mx, mn);
    return 0;
}
