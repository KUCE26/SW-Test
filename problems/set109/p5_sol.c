#include <stdio.h>
#include <stdlib.h>

int t[10005];

// qsort 에 넘기는 오름차순 비교 함수
int compare(const void *p, const void *q) {
    int a = *(const int *)p;
    int b = *(const int *)q;
    return (a > b) - (a < b);
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &t[i]);
    qsort(t, n, sizeof(int), compare);  // 처리 시간이 짧은 작업부터
    long long now = 0;
    long long total = 0;
    for (int i = 0; i < n; i++) {
        total += now;  // 지금까지 흐른 시간만큼 기다림
        now += t[i];
    }
    printf("%lld\n", total);
    return 0;
}
