#include <stdio.h>

int parent[100001];

int findRoot(int x) {
    if (parent[x] == x) return x;
    // ① 여기에 한 줄: 대표를 찾아 parent[x] 에 저장하고 돌려주세요
}

int main(void) {
    int n, q;
    scanf("%d %d", &n, &q);
    for (int i = 1; i <= n; i++) parent[i] = i;
    for (int i = 0; i < q; i++) {
        int type, a, b;
        scanf("%d %d %d", &type, &a, &b);
        int rootA = findRoot(a);
        int rootB = findRoot(b);
        if (type == 0) parent[rootA] = rootB;
        else printf("%s\n", rootA == rootB ? "YES" : "NO");
    }
    return 0;
}
