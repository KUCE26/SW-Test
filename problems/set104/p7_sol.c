#include <stdbool.h>
#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);
    // 우선순위별 대기열: q[p] 의 head[p] 가 맨 앞, tail[p] 가 다음에 넣을 자리
    int q[6][1005], head[6] = {0}, tail[6] = {0};
    bool done = false;
    for (int i = 0; i < n; i++) {
        char cmd;
        scanf(" %c", &cmd);
        if (cmd == 'C') {
            int x, p;
            scanf("%d %d", &x, &p);
            q[p][tail[p]++] = x;
        } else if (cmd == 'G') {
            int p;
            scanf("%d", &p);
            if (p == 5) continue;
            while (head[p] < tail[p]) {  // 앞에서부터 옮겨야 순서가 유지돼요
                q[p + 1][tail[p + 1]++] = q[p][head[p]];
                head[p]++;
            }
        } else {
            for (int p = 5; p >= 1; p--) {
                if (head[p] == tail[p]) continue;
                printf("%d ", q[p][head[p]]);
                head[p]++;
                done = true;
                break;  // 하나만 처리해요
            }
        }
    }
    if (!done) printf("-1");
    printf("\n");
    return 0;
}
