#include <stdbool.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    char p[10];
    int k;
    scanf("%6s %d", p, &k);
    int len = strlen(p);
    int low = 1;
    for (int i = 1; i < len; i++) low *= 10;  // 같은 길이의 가장 작은 수

    int count = 0, first = -1;
    for (int x = low; x < low * 10; x++) {
        if (x % k != 0) continue;
        char s[12];
        sprintf(s, "%d", x);  // 수를 문자열로
        bool ok = true;
        for (int i = 0; i < len; i++) {
            if (p[i] != '?' && p[i] != s[i]) ok = false;  // 남아 있는 숫자와 일치
            if (i > 0 && s[i] == s[i - 1]) ok = false;  // 이웃한 자리는 달라야 해요
        }
        if (ok) {
            count++;
            if (first == -1) first = x;  // 작은 수부터 보므로 처음 것
        }
    }
    printf("%d %d\n", count, first);
    return 0;
}
