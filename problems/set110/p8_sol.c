#include <stdio.h>
#include <stdlib.h>

long long x[100005];

// qsort 에 넘기는 오름차순 비교 함수
int compare(const void *p, const void *q) {
    long long a = *(const long long *)p;
    long long b = *(const long long *)q;
    return (a > b) - (a < b);
}

int main(void) {
    int n, k;
    long long must;
    scanf("%d %d %lld", &n, &k, &must);
    for (int i = 0; i < n; i++) scanf("%lld", &x[i]);
    qsort(x, n, sizeof(long long), compare);
    int q = 0;  // 필수 위치가 정렬한 줄의 몇 번째인지
    while (x[q] < must) q++;
    long long low = 1, high = x[n - 1] - x[0], answer = 0;
    while (low <= high) {
        long long gap = (low + high) / 2;
        int count = 1; // 필수 위치
        long long last = must;
        for (int i = q + 1; i < n; i++) { // 오른쪽으로 설치
            if (x[i] - last >= gap) {
                count++;
                last = x[i];
            }
        }
        last = must;
        for (int i = q - 1; i >= 0; i--) { // 왼쪽으로 설치
            if (last - x[i] >= gap) {
                count++;
                last = x[i];
            }
        }
        if (count >= k) {
            answer = gap;
            low = gap + 1;
        } else {
            high = gap - 1;
        }
    }
    printf("%lld\n", answer);
    return 0;
}
