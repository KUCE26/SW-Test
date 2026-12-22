#include <stdio.h>

int parent[100001];
int member[100001];
long long capacity[100001];

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

int main(void) {
    int n, q, limit;
    scanf("%d %d %d", &n, &q, &limit);
    for (int i = 1; i <= n; i++) {
        scanf("%lld", &capacity[i]);
        parent[i] = i;
        member[i] = 1;
    }
    for (int i = 0; i < q; i++) {
        int type;
        scanf("%d", &type);
        if (type == 1) {
            int a, b;
            scanf("%d %d", &a, &b);
            a = findRoot(a);
            b = findRoot(b);
            if (a == b || member[a] + member[b] > limit) continue; // 최대 서버 수를 넘으면 거절
            parent[a] = b;
            member[b] += member[a];
            capacity[b] += capacity[a];
        } else {
            int a;
            scanf("%d", &a);
            a = findRoot(a);
            printf("%d %lld\n", member[a], capacity[a]);
        }
    }
    return 0;
}
