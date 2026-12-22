#include <stdio.h>
#include <stdlib.h>

int boxA[100005];
int boxB[100005];

// qsort 에 넘기는 오름차순 비교 함수
int compare(const void *p, const void *q) {
    int a = *(const int *)p;
    int b = *(const int *)q;
    return (a > b) - (a < b);
}

int main(void) {
    int a, b, limit;
    scanf("%d %d %d", &a, &b, &limit);
    for (int i = 0; i < a; i++) scanf("%d", &boxA[i]);
    for (int i = 0; i < b; i++) scanf("%d", &boxB[i]);
    qsort(boxA, a, sizeof(int), compare);
    qsort(boxB, b, sizeof(int), compare);
    int pairs = 0;
    int i = 0;      // 1번 창고의 가장 가벼운 상자부터
    int j = b - 1;  // 2번 창고의 가장 무거운 상자부터
    while (i < a && j >= 0) {
        if (boxA[i] + boxB[j] <= limit) {
            pairs++;
            i++;
            j--;
        } else {
            j--;  // 짝이 없는 2번 창고 상자는 혼자
        }
    }
    printf("%d\n", a + b - pairs);  // 짝 하나마다 한 번 덜 올라가요
    return 0;
}
