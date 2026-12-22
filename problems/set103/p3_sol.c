#include <stdio.h>
#include <string.h>

int main(void) {
    int n, m, r, c;
    char a[20][22], cmd[205];
    scanf("%d %d", &n, &m);
    for (int i = 0; i < n; i++) scanf("%20s", a[i]);
    scanf("%d %d %200s", &r, &c, cmd);
    r--;  // 0부터 세기로 바꿈
    c--;

    int skip = 0;
    int len = strlen(cmd);
    for (int i = 0; i < len; i++) {
        int nr = r, nc = c;
        if (cmd[i] == 'U') nr--;
        else if (cmd[i] == 'D') nr++;
        else if (cmd[i] == 'L') nc--;
        else nc++;
        // 밖인지 먼저 보고 그다음 바위인지 검사
        if (nr < 0 || nr >= n || nc < 0 || nc >= m || a[nr][nc] == '#') {
            skip++;
            continue;
        }
        r = nr;
        c = nc;
    }
    printf("%d %d %d\n", r + 1, c + 1, skip);
    return 0;
}
