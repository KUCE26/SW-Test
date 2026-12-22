#include <stdio.h>
#include <stdlib.h>

long long a[100005];

// qsort 에 넘기는 오름차순 비교 함수
int compare(const void *p, const void *q) {
    long long x = *(const long long *)p;
    long long y = *(const long long *)q;
    return (x > y) - (x < y);
}

int main(void) {
    int n;
    long long target;
    scanf("%d %lld", &n, &target);
    for (int i = 0; i < n; i++) scanf("%lld", &a[i]);
    qsort(a, n, sizeof(long long), compare);
    int left = 0, right = n - 1;
    long long best = a[0] + a[1];
    while (left < right) {
        long long sum = a[left] + a[right];
        long long gap = llabs(sum - target);
        long long bestGap = llabs(best - target);
        if (gap < bestGap || (gap == bestGap && sum < best)) best = sum; // 동점이면 작은 합
        if (sum < target) left++; // 더 커져야 함
        else right--;
    }
    printf("%lld\n", best);
    return 0;
}
