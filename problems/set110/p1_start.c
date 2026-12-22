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
            // ① 여기에 한 줄: 가운데 값이 x 보다 작을 때 low 를 옮기세요
        } else {
            // ② 여기에 한 줄: 가운데 값이 x 보다 클 때 high 를 옮기세요
        }
    }
    printf("%d %d\n", position, count);
    return 0;
}
