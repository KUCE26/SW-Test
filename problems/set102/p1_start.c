#include <stdio.h>

int main(void) {
    int n, s;
    int a[100];
    scanf("%d %d", &n, &s);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int count = 0;
    for (int i = 0; i < n; i++) {
        // ① 여기에 한 줄: j 를 도는 for 문을 { 까지 쓰세요
            if (a[i] + a[j] == s) count++;  // 쌍 하나당 한 번
        }
    }
    printf("%d\n", count);
    return 0;
}
