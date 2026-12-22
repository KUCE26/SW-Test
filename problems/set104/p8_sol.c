#include <stdio.h>

int h[100005], ans[100005];
int waiting[100005];  // 아직 답이 없는 번호 (높이는 위로 갈수록 작거나 같아요)

int main(void) {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &h[i]);
        ans[i] = -1;
    }
    int top = 0;
    for (int i = 0; i < 2 * n; i++) {
        int cur = i % n;  // 두 바퀴 돌기
        while (top > 0 && h[waiting[top - 1]] < h[cur]) {
            ans[waiting[top - 1]] = i - waiting[top - 1];
            top--;
        }
        if (i < n) waiting[top++] = i;
    }
    for (int i = 0; i < n; i++) printf("%d ", ans[i]);
    printf("\n");
    return 0;
}
