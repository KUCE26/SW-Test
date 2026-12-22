#include <stdbool.h>
#include <stdio.h>

int n;
int path[10];
bool used[10];

void solve(int depth) {
    if (depth == n) {
        for (int i = 0; i < n; i++) {
            if (i > 0) printf(" ");
            printf("%d", path[i]);
        }
        printf("\n");
        return;
    }
    for (int i = 1; i <= n; i++) {
        if (used[i]) continue;
        used[i] = true;
        path[depth] = i;
        solve(depth + 1);
        // ① 여기에 한 줄: 번호 i 를 다시 쓸 수 있게 되돌리기
    }
}

int main(void) {
    scanf("%d", &n);
    solve(0);
    return 0;
}
