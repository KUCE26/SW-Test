#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int compare(const void *a, const void *b) {
    return strcmp(a, b);
}

int main(void) {
    int n;
    scanf("%d", &n);
    static char w[1000][12];
    for (int i = 0; i < n; i++) scanf("%11s", w[i]);
    // map 대신 정렬하면 같은 단어끼리 이웃해요
    qsort(w, n, sizeof(w[0]), compare);
    int cnt = 0;
    for (int i = 0; i < n; i++) {
        cnt++;
        if (i == n - 1 || strcmp(w[i], w[i + 1]) != 0) {
            printf("%s %d\n", w[i], cnt);
            cnt = 0;
        }
    }
    return 0;
}
