#include <stdio.h>
#include <stdlib.h>

struct Job {
    int p;  // 점수
    int d;  // 마감
};

struct Job job[1005];
int room[1005];  // 시간마다 더 처리할 수 있는 작업 수

// 점수, 마감 순서로 작은 것이 앞
int compare(const void *x, const void *y) {
    const struct Job *a = x;
    const struct Job *b = y;
    if (a->p != b->p) return (a->p > b->p) - (a->p < b->p);
    return (a->d > b->d) - (a->d < b->d);
}

int main(void) {
    int n, d, k, b;
    scanf("%d %d %d %d", &n, &d, &k, &b);
    for (int t = 1; t <= d; t++) room[t] = k;
    for (int i = 0; i < (b > 1 ? b : 1); i++) {
        int t;
        scanf("%d", &t);
        if (t > 0) room[t] = 0;  // 점검 시간
    }
    for (int i = 0; i < n; i++) scanf("%d %d", &job[i].d, &job[i].p);
    qsort(job, n, sizeof(struct Job), compare);
    long long total = 0;
    for (int i = n - 1; i >= 0; i--) {  // 점수가 큰 것부터
        // 마감 안에서 가장 늦은 빈 시간에 넣기
        for (int t = job[i].d; t >= 1; t--) {
            if (room[t] > 0) {
                room[t]--;
                total += job[i].p;
                break;
            }
        }
    }
    printf("%lld\n", total);
    return 0;
}
