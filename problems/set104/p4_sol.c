#include <stdio.h>

int main(void) {
    int n;
    scanf("%d", &n);
    char text[1005];
    int len = 0;  // 문서의 길이
    // 되돌리기 스택: (명령, 글자)를 두 배열에 나눠 담아요
    char histCmd[1005], histChar[1005];
    int top = 0;
    for (int i = 0; i < n; i++) {
        char cmd;
        scanf(" %c", &cmd);
        if (cmd == 'W') {
            char c;
            scanf(" %c", &c);
            text[len++] = c;
            histCmd[top] = 'W';
            histChar[top] = c;
            top++;
        } else if (cmd == 'D') {
            if (len == 0) continue;  // 바뀐 것이 없으면 기록하지 않아요
            histCmd[top] = 'D';
            histChar[top] = text[len - 1];
            top++;
            len--;
        } else {
            if (top == 0) continue;
            top--;
            if (histCmd[top] == 'W') len--;
            else text[len++] = histChar[top];
        }
    }
    text[len] = '\0';
    if (len == 0) printf("EMPTY\n");
    else printf("%s\n", text);
    return 0;
}
