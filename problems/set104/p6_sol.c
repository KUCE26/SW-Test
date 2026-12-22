#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    int n;
    scanf("%d", &n);
    long long st[505];
    int top = 0;  // 스택에 든 개수
    for (int i = 0; i < n; i++) {
        char t[10];
        scanf("%9s", t);
        if (strcmp(t, "+") == 0 || strcmp(t, "-") == 0 ||
            strcmp(t, "*") == 0 || strcmp(t, "/") == 0) {
            if (top < 2) {
                printf("ERROR\n");
                return 0;
            }
            long long b = st[--top];  // 먼저 꺼낸 값이 오른쪽
            long long a = st[--top];
            if (t[0] == '/' && b == 0) {
                printf("ERROR\n");
                return 0;
            }
            if (t[0] == '+') st[top++] = a + b;
            else if (t[0] == '-') st[top++] = a - b;
            else if (t[0] == '*') st[top++] = a * b;
            else st[top++] = a / b;
        } else {
            st[top++] = atoi(t);
        }
    }
    if (top != 1) printf("ERROR\n");
    else printf("%lld\n", st[0]);
    return 0;
}
