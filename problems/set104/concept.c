#include <stdio.h>

int main(void) {
    int st[100], top = 0;    // 스택과 든 개수
    st[top++] = 1;           // 위에 쌓기
    if (top > 0) {
        int x = st[top - 1];  // 맨 위 보기
        top--;                // 맨 위 버리기
    }

    int queue[100], head = 0, tail = 0;
    queue[tail++] = 1;       // 뒤에 줄 서기
    while (head < tail) {
        int front = queue[head];  // 맨 앞 보기
        head++;                   // 맨 앞 내보내기
    }
    return 0;
}
