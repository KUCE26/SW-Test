#include <stdbool.h>
#include <stdio.h>

int main(void) {
    int n, sum = 0;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            int x;
            scanf("%d", &x);
            bool edge = (i == 0 || i == n - 1 || j == 0 || j == n - 1);  // 테두리
            bool diag = (i == j || i + j == n - 1);  // 두 대각선
            if (edge || diag) sum += x;  // 겹쳐도 한 번만
        }
    }
    printf("%d\n", sum);
    return 0;
}
