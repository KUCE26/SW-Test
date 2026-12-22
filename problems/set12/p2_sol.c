#include <stdio.h>
#include <string.h>

int main(void) {
    char s[205];
    fgets(s, sizeof(s), stdin);
    s[strcspn(s, "\r\n")] = '\0';  // fgets 는 줄바꿈까지 읽으므로 지워요
    int len = strlen(s);
    int words = 1;
    for (int i = 0; i < len; i++) {
        if (s[i] == ' ') words++;
    }
    printf("단어 수: %d\n", words);
    // 양 끝 글자를 서로 바꿔 가며 뒤집기
    for (int i = 0, j = len - 1; i < j; i++, j--) {
        char t = s[i];
        s[i] = s[j];
        s[j] = t;
    }
    printf("%s\n", s);
    return 0;
}
