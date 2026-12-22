#include <stdio.h>

int dr[4] = {-1, 0, 1, 0};
int dc[4] = {0, 1, 0, -1};

int main(void) {
    int n, t, r, c, d;
    char a[15][17];
    scanf("%d %d", &n, &t);
    for (int i = 0; i < n; i++) scanf("%15s", a[i]);
    scanf("%d %d %d", &r, &c, &d);
    r--;
    c--;

    char arrows[] = "^>v<";  // 순서가 방향 번호와 같아요
    int cells = 0;
    while (t--) {
        int speed = 1 + cells / 2;  // 턴 시작에 한 번만 정함
        if (speed > 3) speed = 3;
        for (int step = 0; step < speed; step++) {
            int nr = r + dr[d], nc = c + dc[d];
            if (nr < 0 || nr >= n || nc < 0 || nc >= n || a[nr][nc] == '#') {
                d = (d + 1) % 4;
                break;  // 이번 턴 끝
            }
            r = nr;
            c = nc;
            if (a[r][c] == '*') {
                cells++;
                a[r][c] = '.';
            }
            for (int k = 0; k < 4; k++)
                if (a[r][c] == arrows[k]) d = k;
        }
    }
    printf("%d %d %d\n", r + 1, c + 1, cells);
    return 0;
}
