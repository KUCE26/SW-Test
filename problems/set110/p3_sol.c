#include <stdio.h>
#include <stdlib.h>

int value[100005];

// qsort 에 넘기는 오름차순 비교 함수
int compare(const void *p, const void *q) {
    int a = *(const int *)p;
    int b = *(const int *)q;
    return (a > b) - (a < b);
}

// x 이상인 첫 자리의 번호
int lowerBound(int n, int x) {
    int low = 0, high = n;
    while (low < high) {
        int mid = (low + high) / 2;
        if (value[mid] < x) low = mid + 1;
        else high = mid;
    }
    return low;
}

// x 보다 큰 첫 자리의 번호
int upperBound(int n, int x) {
    int low = 0, high = n;
    while (low < high) {
        int mid = (low + high) / 2;
        if (value[mid] <= x) low = mid + 1;
        else high = mid;
    }
    return low;
}

int main(void) {
    int n, q;
    scanf("%d %d", &n, &q);
    for (int i = 0; i < n; i++) scanf("%d", &value[i]);
    qsort(value, n, sizeof(int), compare); // 이분 탐색 전에 정렬
    for (int i = 0; i < q; i++) {
        int x;
        scanf("%d", &x);
        int first = lowerBound(n, x);
        int last = upperBound(n, x);
        int count = last - first; // x 와 같은 값의 개수
        if (count == 0) printf("0 -1\n");
        else printf("%d %d\n", count, first + 1);
    }
    return 0;
}
