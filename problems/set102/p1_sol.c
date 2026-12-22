#include <stdio.h>

int main(void) {
    int n, s;
    int a[100];
    scanf("%d %d", &n, &s);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int count = 0;
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (a[i] + a[j] == s) count++;  // 쌍 하나당 한 번
        }
    }
    printf("%d\n", count);
    return 0;
}
