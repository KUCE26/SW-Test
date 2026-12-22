#include <stdio.h>

int main(void) {
    int n, m;
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) {
        int sum = 0;  // 줄마다 새로 0부터
        for (int j = 0; j < m; j++) {
            int x;
            scanf("%d", &x);
            // ① 여기에 한 줄: x 를 sum 에 더하세요
        }
        printf("%d\n", sum);  // 한 줄이 끝나면 출력
    }
    return 0;
}
