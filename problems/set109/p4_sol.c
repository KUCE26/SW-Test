#include <stdio.h>
#include <stdlib.h>

int shaft[100005];
int bearing[100005];

// qsort 에 넘기는 오름차순 비교 함수
int compare(const void *p, const void *q) {
    int a = *(const int *)p;
    int b = *(const int *)q;
    return (a > b) - (a < b);
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &shaft[i]);
    for (int i = 0; i < n; i++) scanf("%d", &bearing[i]);
    qsort(shaft, n, sizeof(int), compare);
    qsort(bearing, n, sizeof(int), compare);
    long long sum = 0;  // int 범위를 넘을 수 있어요
    for (int i = 0; i < n; i++) sum += abs(shaft[i] - bearing[i]);  // 같은 순위끼리
    printf("%lld\n", sum);
    return 0;
}
