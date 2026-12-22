#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct Person {
    char name[12];
    int score;
};

// 점수 내림차순, 점수가 같으면 이름 오름차순
int compare(const void *a, const void *b) {
    const struct Person *x = a, *y = b;
    if (x->score != y->score) return (x->score < y->score) - (x->score > y->score);
    return strcmp(x->name, y->name);
}

int main(void) {
    int n;
    scanf("%d", &n);
    struct Person v[100];
    for (int i = 0; i < n; i++) scanf("%11s %d", v[i].name, &v[i].score);
    qsort(v, n, sizeof(v[0]), compare);
    for (int i = 0; i < n; i++) printf("%s %d\n", v[i].name, v[i].score);
    return 0;
}
