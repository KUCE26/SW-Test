#include <stdio.h>

char s[100005];
char st[100005];  // 문자열을 스택처럼 사용

int main(void) {
    scanf("%100000s", s);
    int top = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        char c = s[i];
        if (top > 0 && st[top - 1] == c) top--;  // 같은 글자가 붙으면 둘 다 지워요
        else st[top++] = c;
    }
    st[top] = '\0';  // 문자열의 끝 표시
    if (top == 0) printf("EMPTY\n");
    else printf("%s\n", st);
    return 0;
}
