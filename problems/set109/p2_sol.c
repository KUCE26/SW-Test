#include <stdio.h>

int main(void) {
    int money;
    int coin[5] = {500, 100, 50, 10, 1};
    int count = 0;
    scanf("%d", &money);
    for (int i = 0; i < 5; i++) {
        count += money / coin[i];
        money %= coin[i];
    }
    printf("%d\n", count);
    return 0;
}
