#include <stdio.h>

int main(void) {
    int n, k;
    scanf("%d %d", &n, &k);
    // 배열 큐: 뒤로 옮길 때마다 한 칸씩 더 쓰므로 N + K 칸이 필요해요
    int queue[1105], head = 0, tail = 0;
    for (int i = 0; i < n; i++) {
        int id;
        scanf("%d", &id);
        queue[tail++] = id;
    }
    for (int t = 0; t < k; t++) {
        queue[tail++] = queue[head++];
    }
    while (head < tail) {
        printf("%d ", queue[head]);
        head++;
    }
    printf("\n");
    return 0;
}
