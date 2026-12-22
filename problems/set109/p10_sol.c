#include <stdio.h>
#include <stdlib.h>

struct Part {
    int a, b, q;
};

struct Part part[1005];

int cmp(const void *p, const void *r) {
    const struct Part *x = p;
    const struct Part *y = r;
    if (x->q != y->q) return y->q - x->q;    // 긴급 부품 먼저 (q 는 0 또는 1)
    int gx = (x->a < x->b) ? 0 : 1;          // 0: 절삭이 짧은 모둠 (앞)
    int gy = (y->a < y->b) ? 0 : 1;
    if (gx != gy) return gx - gy;
    if (gx == 0) return (x->a > y->a) - (x->a < y->a);  // 앞 모둠은 절삭이 짧은 순
    return (x->b < y->b) - (x->b > y->b);    // 뒤 모둠은 도장이 긴 순
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d %d %d", &part[i].a, &part[i].b, &part[i].q);
    qsort(part, n, sizeof(struct Part), cmp);
    int cut = 0;    // 절삭이 끝난 시각
    int paint = 0;  // 도장이 끝난 시각
    for (int i = 0; i < n; i++) {
        cut += part[i].a;
        paint = (paint > cut ? paint : cut) + part[i].b;
    }
    printf("%d\n", paint);
    return 0;
}
