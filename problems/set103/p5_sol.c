#include <stdio.h>

int main(void) {
    int n, m;
    char a[20][22];
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) scanf("%20s", a[i]);

    for (int c = 0; c < m; c++) {
        int bottom = n - 1;  // 다음 상자가 놓일 행
        for (int r = n - 1; r >= 0; r--) {  // 아래에서 위로
            if (a[r][c] == '#') {
                bottom = r - 1;  // 선반 바로 위부터 다시 쌓기
            } else if (a[r][c] != '.') {
                char box = a[r][c];
                a[r][c] = '.';
                a[bottom][c] = box;  // 제자리여도 안전
                bottom--;
            }
        }
    }
    for (int i = 0; i < n; i++) printf("%s\n", a[i]);
    return 0;
}
