#include <stdio.h>

int main(void) {
    int t;
    scanf("%d", &t);                       // 테스트의 수
    for (int tc = 1; tc <= t; tc++) {
        int n;
        static int a[100000];              // 크기는 지문의 최댓값에 맞춰요
        scanf("%d", &n);
        for (int i = 0; i < n; i++) scanf("%d", &a[i]);

        long long sum = 0;                 // 합계는 테스트마다 0부터
        for (int i = 0; i < n; i++) sum += a[i];
        printf("#%d %lld\n", tc, sum);
    }
    return 0;
}
