#include <stdio.h>

int dr[4] = {-1, 1, 0, 0};  // 위, 아래, 왼쪽, 오른쪽
int dc[4] = {0, 0, -1, 1};

int main(void) {
    int n, m, r, c;
    int a[20][20];
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            scanf("%d", &a[i][j]);
    scanf("%d %d", &r, &c);
    int sum = 0;
    for (int d = 0; d < 4; d++) {
        // ① 여기에 한 줄: 이웃의 행 nr 을 선언하고 구하세요
        // ② 여기에 한 줄: 이웃의 열 nc 를 선언하고 구하세요
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;  // 격자 밖은 건너뜀
        sum += a[nr][nc];
    }
    printf("%d\n", sum);
    return 0;
}
