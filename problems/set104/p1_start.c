#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);
    int st[100], top = 0;  // 스택과 든 개수
    for (int i = 0; i < n; i++) {
        int box;
        scanf("%d", &box);
        st[top++] = box;
    }
    while (top > 0) {
        // ① 맨 위 값을 int x 에 담고, 스택에서 꺼내세요
        printf("%d ", x);
    }
    printf("\n");
    return 0;
}
