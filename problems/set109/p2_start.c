#include <stdio.h>

int main(void) {
    int money;
    int coin[5] = {500, 100, 50, 10, 1};
    int count = 0;
    scanf("%d", &money);
    for (int i = 0; i < 5; i++) {
        // ① 여기에 한 줄: coin[i] 동전의 개수를 count 에 더하기
        // ② 여기에 한 줄: 남은 금액 구하기
    }
    printf("%d\n", count);
    return 0;
}
