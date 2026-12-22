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
            // ① 여기에 한 줄: x 를 부모 번호로 바꾸세요
            depth++;
        }
        printf("%d\n", depth);
    }
    return 0;
}
