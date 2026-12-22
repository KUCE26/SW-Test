#include <stdio.h>
#include <stdlib.h>

int n, k;
int num[20];
int pick[20];

// qsort 에 넘기는 오름차순 비교 함수
int compare(const void *p, const void *q) {
    int a = *(const int *)p;
    int b = *(const int *)q;
    return (a > b) - (a < b);
}

void solve(int start, int cnt) {
    if (cnt == k) {
        for (int i = 0; i < k; i++) {
            if (i > 0) printf(" ");
            printf("%d", pick[i]);
        }
        printf("\n");
        return;
    }
    for (int i = start; i < n; i++) {
        pick[cnt] = num[i];
        solve(i + 1, cnt + 1);  // 다음에는 i 뒤의 제품만 골라요
    }
}

int main(void) {
    scanf("%d %d", &n, &k);
    for (int i = 0; i < n; i++) scanf("%d", &num[i]);
    qsort(num, n, sizeof(int), compare);  // 정렬해 두면 출력 순서가 저절로 맞아요
    solve(0, 0);
    return 0;
}
