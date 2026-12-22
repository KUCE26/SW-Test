#include <stdio.h>
#include <stdlib.h>

struct Item { int s, e; };
struct Item item[100005];

int cmp(const void *p, const void *q) {
    const struct Item *a = p, *b = q;
    if (a->e != b->e) return (a->e > b->e) - (a->e < b->e);  // 첫째 기준
    return (a->s > b->s) - (a->s < b->s);                    // 같으면 둘째 기준
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d %d", &item[i].s, &item[i].e);
    qsort(item, n, sizeof(struct Item), cmp);
    int count = 0, last = 0;
    for (int i = 0; i < n; i++) {
        if (item[i].s >= last) {       // 고를 수 있으면 바로 고름
            count++;
            last = item[i].e;
        }
    }
    printf("%d\n", count);
    return 0;
}
