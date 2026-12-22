#include <stdio.h>
#include <stdlib.h>

struct Student {
    int num;
    int score;
};

// a 가 b 보다 앞에 와야 하면 음수 (qsort 비교 함수)
int cmp(const void *p, const void *q) {
    const struct Student *a = p;
    const struct Student *b = q;
    if (a->score != b->score) return (a->score < b->score) - (a->score > b->score);
    return (a->num > b->num) - (a->num < b->num);
}

struct Student s[1005];

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d %d", &s[i].num, &s[i].score);
    qsort(s, n, sizeof(struct Student), cmp);
    for (int i = 0; i < n; i++) {
        if (i > 0) printf(" ");
        printf("%d", s[i].num);
    }
    printf("\n");
    return 0;
}
