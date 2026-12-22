#include <stdio.h>
#include <stdlib.h>

struct Line {
    int a, b;
    long long cost;
};

int parent[1001];
struct Line lines[102005];  // 발전기 1000 + 새 송전선 100000 + 놓인 송전선 1000

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

// 비용이 싼 것이 앞으로 오는 qsort 비교 함수
int cheaper(const void *p, const void *q) {
    const struct Line *x = p;
    const struct Line *y = q;
    return (x->cost > y->cost) - (x->cost < y->cost);
}

int main(void) {
    int n, m, k;
    scanf("%d %d %d", &n, &m, &k);
    int count = 0;  // lines 에 담은 송전선의 수
    for (int i = 1; i <= n; i++) {
        long long generator;
        scanf("%lld", &generator);
        if (generator >= 0) {
            lines[count].a = 0;  // 발전기 = 0번(전력원)과 잇기
            lines[count].b = i;
            lines[count].cost = generator;
            count++;
        }
    }
    for (int i = 0; i < m; i++) {
        struct Line r;
        scanf("%d %d %lld", &r.a, &r.b, &r.cost);
        lines[count++] = r;
    }
    for (int i = 0; i < k; i++) {
        int a, b;
        scanf("%d %d", &a, &b);
        lines[count].a = a;  // 이미 놓인 송전선은 비용 0
        lines[count].b = b;
        lines[count].cost = 0;
        count++;
    }
    for (int i = 0; i <= n; i++) parent[i] = i;
    qsort(lines, count, sizeof(struct Line), cheaper);
    long long total = 0;
    int joined = 0;
    for (int i = 0; i < count; i++) {
        int a = findRoot(lines[i].a);
        int b = findRoot(lines[i].b);
        if (a == b) continue;
        parent[a] = b;
        total += lines[i].cost;
        joined++;
    }
    if (joined == n) printf("%lld\n", total);
    else printf("-1\n");
    return 0;
}
