#include <stdio.h>

int main(void) {
    int n, q;
    int parent[1001];
    scanf("%d %d", &n, &q);
    for (int i = 2; i <= n; i++) scanf("%d", &parent[i]);
    for (int i = 0; i < q; i++) {
        int x;
        scanf("%d", &x);
        int depth = 0;
        while (x != 1) {
            x = parent[x];
            depth++;
        }
        printf("%d\n", depth);
    }
    return 0;
}
