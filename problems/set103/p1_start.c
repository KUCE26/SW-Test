#include <stdio.h>
#include <string.h>

int dr[4] = {-1, 0, 1, 0};  // 위, 오른쪽, 아래, 왼쪽
int dc[4] = {0, 1, 0, -1};

int main(void) {
    char cmd[105];
    scanf("%100s", cmd);
    int len = strlen(cmd);
    int r = 0, c = 0, d = 0;
    for (int i = 0; i < len; i++) {
        if (cmd[i] == 'R') {
            // ① 여기에 한 줄: d 를 오른쪽으로 90도 돌리세요
        } else {
            r += dr[d];  // 보는 방향으로 한 칸
            c += dc[d];
        }
    }
    printf("%d %d %d\n", r, c, d);
    return 0;
}
