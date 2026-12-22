#include <stdio.h>
#include <stdlib.h>

struct Light {
    int s;
    int e;
};

struct Light light[100005];

// 왼쪽 끝, 오른쪽 끝 순서로 비교해요
int compare(const void *p, const void *q) {
    const struct Light *a = p;
    const struct Light *b = q;
    if (a->s != b->s) return (a->s > b->s) - (a->s < b->s);
    return (a->e > b->e) - (a->e < b->e);
}

int main(void) {
    int n, length;
    scanf("%d %d", &n, &length);
    for (int i = 0; i < n; i++) scanf("%d %d", &light[i].s, &light[i].e);
    qsort(light, n, sizeof(struct Light), compare);
    int covered = 0;  // 0부터 여기까지 비춤
    int count = 0;
    int i = 0;
    while (covered < length) {
        int far = covered;
        // 빈틈없이 이어지는 조명 중 가장 멀리 비추는 것
        while (i < n && light[i].s <= covered) {
            if (light[i].e > far) far = light[i].e;
            i++;
        }
        if (far == covered) {
            printf("-1\n");
            return 0;
        }
        covered = far;
        count++;
    }
    printf("%d\n", count);
    return 0;
}
