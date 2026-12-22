#include <stdio.h>

int main(void) {
    int n, x;
    int a[1000];
    scanf("%d %d", &n, &x);
    for (int i = 0; i < n; i++) scanf("%d", &a[i]);
    int low = 0, high = n - 1;
    int position = -1, count = 0;
    while (low <= high) {
        int mid = (low + high) / 2;
        count++;
        if (a[mid] == x) {
            position = mid + 1;
            break;
        }
        if (a[mid] < x) {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    printf("%d %d\n", position, count);
    return 0;
}
