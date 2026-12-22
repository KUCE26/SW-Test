#include <stdbool.h>
#include <stdio.h>

void swap(int *x, int *y) {
    int temp = *x;
    *x = *y;
    *y = temp;
}

// C++ 의 next_permutation: 사전순 다음 순열로 바꾸고, 마지막이었으면 false
bool next_permutation(int *a, int n) {
    int i = n - 2;
    while (i >= 0 && a[i] >= a[i + 1]) i--;
    if (i < 0) return false;
    int j = n - 1;
    while (a[j] <= a[i]) j--;
    swap(&a[i], &a[j]);
    for (int l = i + 1, r = n - 1; l < r; l++, r--) swap(&a[l], &a[r]);
    return true;
}

int main(void) {
    int n;
    int first[8], t[8][8];
    scanf("%d", &n);
    for (int i = 0; i < n; i++) scanf("%d", &first[i]);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            scanf("%d", &t[i][j]);

    int order[8], answer[8];
    for (int i = 0; i < n; i++) order[i] = i;  // 오름차순에서 시작
    int best = 1000000;
    do {
        int sum = first[order[0]];
        for (int i = 0; i + 1 < n; i++) sum += t[order[i]][order[i + 1]];
        if (sum < best) {  // 사전순으로 보므로 처음 것이 남아요
            best = sum;
            for (int i = 0; i < n; i++) answer[i] = order[i];
        }
    } while (next_permutation(order, n));

    printf("%d\n", best);
    for (int i = 0; i < n; i++) {
        if (i > 0) printf(" ");
        printf("%d", answer[i] + 1);
    }
    printf("\n");
    return 0;
}
