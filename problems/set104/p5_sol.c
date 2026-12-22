#include <stdbool.h>
#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);
    // 벨트마다 배열 큐 하나씩
    int belt[2][1005], head[2] = {0, 0}, tail[2] = {0, 0};
    int turn = 0;  // 다음에 우선인 벨트 (0: A, 1: B)
    bool checked = false;
    for (int i = 0; i < n; i++) {
        char cmd;
        scanf(" %c", &cmd);
        if (cmd == 'S') {
            int pick = turn;
            if (head[pick] == tail[pick]) pick = 1 - pick;
            if (head[pick] == tail[pick]) continue;
            printf("%d ", belt[pick][head[pick]]);
            head[pick]++;
            turn = 1 - pick;  // 실제로 검사한 벨트의 반대
            checked = true;
        } else {
            int x;
            scanf("%d", &x);
            int b = cmd - 'A';
            belt[b][tail[b]++] = x;
        }
    }
    if (!checked) printf("-1");
    printf("\n");
    return 0;
}
