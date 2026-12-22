#include <stdio.h>

long long sum[100005]; // sum[i] = 1번부터 i번까지의 합

int main(void) {
    int n, q;
    scanf("%d %d", &n, &q);
    for (int i = 1; i <= n; i++) {
        long long value;
        scanf("%lld", &value);
        sum[i] = sum[i - 1] + value;
    }
    for (int i = 0; i < q; i++) {
        int left, right;
        scanf("%d %d", &left, &right);
        printf("%lld\n", sum[right] - sum[left - 1]); // 앞부분 빼기
    }
    return 0;
}
