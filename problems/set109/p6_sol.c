#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char num[105][12];

// a를 b보다 앞에 둘 때가 더 크면 음수 (qsort 에서 a 가 앞으로 와요)
int cmp(const void *p, const void *q) {
    const char *a = p;
    const char *b = q;
    char ab[24], ba[24];
    sprintf(ab, "%s%s", a, b);
    sprintf(ba, "%s%s", b, a);
    return strcmp(ba, ab);  // 길이가 같아서 글자 순서가 곧 크기 순서
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%11s", num[i]);
    qsort(num, n, sizeof(num[0]), cmp);
    if (strcmp(num[0], "0") == 0) {  // 맨 앞이 0이면 전부 0
        printf("0\n");
        return 0;
    }
    for (int i = 0; i < n; i++) printf("%s", num[i]);
    printf("\n");
    return 0;
}
