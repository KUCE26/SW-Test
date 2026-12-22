#include <stdio.h>
#include <stdlib.h>

struct Booking {
    int end;
    int start;
};

struct Booking booking[100005];

// 종료 시각, 시작 시각 순서로 비교해요
int compare(const void *p, const void *q) {
    const struct Booking *a = p;
    const struct Booking *b = q;
    if (a->end != b->end) return (a->end > b->end) - (a->end < b->end);
    return (a->start > b->start) - (a->start < b->start);
}

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d %d", &booking[i].start, &booking[i].end);
    qsort(booking, n, sizeof(struct Booking), compare);  // 일찍 끝나는 신청부터
    int count = 0;
    int last = 0;  // 마지막으로 승인한 신청의 종료 시각
    for (int i = 0; i < n; i++) {
        if (booking[i].start >= last) {
            count++;
            last = booking[i].end;
        }
    }
    printf("%d\n", count);
    return 0;
}
