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
        int x = st[--top];
        printf("%d ", x);
    }
    printf("\n");
    return 0;
}
