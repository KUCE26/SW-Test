#include <stdio.h>

long long h[100005];

int main(void) {
    int n;
    long long need, k;
    scanf("%d %lld %lld", &n, &need, &k);
    long long high = 0;
    for (int i = 0; i < n; i++) {
        scanf("%lld", &h[i]);
        if (h[i] > high) high = h[i];
    }
    long long low = 0, answer = -1;
    while (low <= high) {
        long long mid = (low + high) / 2;
        long long total = 0;
        for (int i = 0; i < n; i++) {
            if (h[i] - mid >= k) total += h[i] - mid; // 짧은 조각은 버림
        }
        if (total >= need) {
            answer = mid; // 가능하면 더 높여 보기
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    printf("%lld\n", answer);
    return 0;
}
