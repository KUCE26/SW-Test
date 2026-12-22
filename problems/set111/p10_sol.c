#include <stdbool.h>
#include <stdio.h>

int parent[100001];
long long member[100001];
long long joinedPairs = 0; // 서로 갈 수 있는 도시 쌍의 수

int roadFrom[100001], roadTo[100001], order[100001];
bool closed[100001];
long long answer[100001];

int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);
}

void unite(int a, int b) {
    a = findRoot(a);
    b = findRoot(b);
    if (a == b) return;
    joinedPairs += member[a] * member[b];
    parent[a] = b;
    member[b] += member[a];
}

int main(void) {
    int n, m, k;
    scanf("%d %d %d", &n, &m, &k);
    for (int i = 0; i < m; i++) scanf("%d %d", &roadFrom[i], &roadTo[i]);
    for (int i = 0; i < k; i++) {
        scanf("%d", &order[i]);
        order[i]--;
        closed[order[i]] = true;
    }
    for (int i = 1; i <= n; i++) {
        parent[i] = i;
        member[i] = 1;
    }
    for (int i = 0; i < m; i++) {
        if (!closed[i]) unite(roadFrom[i], roadTo[i]); // 끝까지 남는 도로
    }
    long long all = (long long)n * (n - 1) / 2;
    int cut = -1; // 1번과 N번이 처음 끊기는 폐쇄 차례
    for (int i = k - 1; i >= 0; i--) { // 거꾸로 다시 잇기
        answer[i] = all - joinedPairs;
        bool before = findRoot(1) == findRoot(n);
        unite(roadFrom[order[i]], roadTo[order[i]]);
        if (!before && findRoot(1) == findRoot(n)) cut = i + 1;
    }
    if (findRoot(1) != findRoot(n)) cut = 0; // 처음부터 못 감
    for (int i = 0; i < k; i++) {
        if (i > 0) printf(" ");
        printf("%lld", answer[i]);
    }
    printf("\n%d\n", cut);
    return 0;
}
