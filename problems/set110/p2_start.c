#include <stdio.h>

// a[0] ~ a[n-1] 에서 x 이상인 첫 자리의 번호 (모두 x 보다 작으면 n)
int lowerBound(const int a[], int n, int x) {
    int low = 0, high = n;
    while (low < high) {
        int mid = (low + high) / 2;
        if (a[mid] < x) low = mid + 1;
        else high = mid;
    }
    return low;
}

int main(void) {
    int n, q;
    scanf("%d %d", &n, &q);
    int a[1000];
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    for (int i = 0; i < q; i++) {
        int x;
        scanf("%d", &x);
        // ① 여기에 한 줄: x 이상인 첫 자리의 번호를 int index 에 담으세요
        if (i > 0) printf(" ");
        printf("%d", index + 1);
    }
    printf("\n");
    return 0;
}
