#include <stdio.h>
#include <stdlib.h>

// qsort 비교 함수: 오름차순
int compare(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

int main(void) {
    int n;
    scanf("%d", &n);
    int v[1000];
    for (int i = 0; i < n; i++) scanf("%d", &v[i]);
    qsort(v, n, sizeof(int), compare);
    for (int i = 0; i < n; i++) printf("%d%s", v[i], i + 1 < n ? " " : "\n");
    // 오름차순 결과를 뒤에서부터 출력하면 내림차순
    for (int i = n - 1; i >= 0; i--) printf("%d%s", v[i], i > 0 ? " " : "\n");
    return 0;
}
