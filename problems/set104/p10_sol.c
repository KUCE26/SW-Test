#include <stdbool.h>
#include <stdio.h>
#include <string.h>

// 스택 두 개: 배열과 든 개수
long long num[205];
int numTop = 0;
char op[205];
int opTop = 0;

int level(char c) {
    if (c == '*' || c == '/') return 2;
    if (c == '+' || c == '-') return 1;
    return 0;  // 여는 괄호
}

bool calc(void) {  // 맨 위 기호 하나 계산
    char c = op[--opTop];
    long long b = num[--numTop];
    long long a = num[--numTop];
    if (c == '/' && b == 0) return false;
    if (c == '+') num[numTop++] = a + b;
    else if (c == '-') num[numTop++] = a - b;
    else if (c == '*') num[numTop++] = a * b;
    else num[numTop++] = a / b;
    return true;
}

bool solve(const char *s) {
    int len = strlen(s);
    for (int i = 0; i < len; i++) {
        char c = s[i];
        if (c >= '0' && c <= '9') {
            long long x = 0;
            while (i < len && s[i] >= '0' && s[i] <= '9') x = x * 10 + (s[i++] - '0');
            i--;
            num[numTop++] = x;
        } else if (c == '(' || c == '[' || c == '{') {
            op[opTop++] = c;
        } else if (c == ')' || c == ']' || c == '}') {
            while (opTop > 0 && level(op[opTop - 1]) > 0)
                if (!calc()) return false;
            char open = '(';
            if (c == ']') open = '[';
            if (c == '}') open = '{';
            if (opTop == 0 || op[opTop - 1] != open) return false;
            opTop--;
        } else {
            while (opTop > 0 && level(op[opTop - 1]) >= level(c))  // 같은 순위는 왼쪽부터
                if (!calc()) return false;
            op[opTop++] = c;
        }
    }
    while (opTop > 0) {
        if (level(op[opTop - 1]) == 0) return false;  // 닫히지 않은 괄호
        if (!calc()) return false;
    }
    return true;
}

int main(void) {
    char s[205];
    scanf("%200s", s);
    if (solve(s)) printf("%lld\n", num[numTop - 1]);
    else printf("ERROR\n");
    return 0;
}
