#include <stdbool.h>
#include <stdio.h>
#include <string.h>

int dr[4] = {-1, 0, 1, 0};
int dc[4] = {0, 1, 0, -1};

int main(void) {
    int n, m, g;
    char cmd[405];
    scanf("%d %d %d %400s", &n, &m, &g, cmd);
    bool body[20][20] = {{false}};  // 차량이 있는 칸
    // 덱 대신 배열: 머리는 front - 1 번, 꼬리는 back 번에 있어요
    int tr[405], tc[405], back = 0, front = 0;
    tr[front] = 0;
    tc[front] = 0;
    front++;
    body[0][0] = true;
    int d = 1;

    int total = strlen(cmd);
    for (int t = 1; t <= total; t++) {
        if (cmd[t - 1] == 'L') d = (d + 3) % 4;
        if (cmd[t - 1] == 'R') d = (d + 1) % 4;
        int nr = tr[front - 1] + dr[d];
        int nc = tc[front - 1] + dc[d];
        int len = front - back;
        if (t % g != 0) {  // 늘어나지 않는 초: 꼬리를 먼저 비워요
            body[tr[back]][tc[back]] = false;
            back++;
        }
        if (nr < 0 || nr >= n || nc < 0 || nc >= m || body[nr][nc]) {
            printf("%d %d\n", t, len);
            return 0;
        }
        tr[front] = nr;  // 새 머리
        tc[front] = nc;
        front++;
        body[nr][nc] = true;
    }
    printf("%d %d\n", -1, front - back);
    return 0;
}
