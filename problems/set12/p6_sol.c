#include <stdbool.h>
#include <stdio.h>

int main(void) {
    char s[1005];
    scanf("%1000s", s);
    char st[1005];  // 스택
    int top = 0;    // 스택에 든 개수
    bool ok = true;
    for (int i = 0; s[i] != '\0'; i++) {
        char c = s[i];
        if (c == '(' || c == '[' || c == '{') {
            st[top++] = c;
        } else {
            if (top == 0) {
                ok = false;
                break;
            }
            char t = st[--top];
            if ((c == ')' && t != '(') || (c == ']' && t != '[') || (c == '}' && t != '{')) {
                ok = false;
                break;
            }
        }
    }
    if (top != 0) ok = false;
    printf("%s\n", ok ? "YES" : "NO");
    return 0;
}
