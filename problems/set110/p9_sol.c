#include <stdio.h>
#include <stdlib.h>

int a[100005];
int sorted[100005];
int id[100005];     // id[i]: i번 장비 번호를 0 ~ n-1 로 바꾼 값
int count[100005];  // 구간 안 장비 번호별 개수

// qsort 에 넘기는 오름차순 비교 함수
int compare(const void *p, const void *q) {
    int x = *(const int *)p;
    int y = *(const int *)q;
    return (x > y) - (x < y);
}

int main(void) {
    int n, k, errorLimit;
    scanf("%d %d %d", &n, &k, &errorLimit);
    for (int i = 0; i < n; i++) {
        scanf("%d", &a[i]);
        sorted[i] = a[i];
    }
    // C 에는 map 이 없어서, 장비 번호를 정렬한 줄에서의 자리 번호로 바꿔 배열에 세요
    qsort(sorted, n, sizeof(int), compare);
    for (int i = 0; i < n; i++) {
        int low = 0, high = n;
        while (low < high) {
            int mid = (low + high) / 2;
            if (sorted[mid] < a[i]) low = mid + 1;
            else high = mid;
        }
        id[i] = low;
    }
    int kinds = 0;  // 구간 안 장비 번호의 가짓수
    int left = 0, errors = 0, bestLength = 0, bestStart = 0;
    for (int right = 0; right < n; right++) {
        if (a[right] == 0) {
            errors++;
        } else {
            if (count[id[right]] == 0) kinds++;
            count[id[right]]++;
        }
        while (kinds > k || errors > errorLimit) {
            if (a[left] == 0) {
                errors--;
            } else {
                count[id[left]]--;
                if (count[id[left]] == 0) kinds--; // 가짓수에서 빼기
            }
            left++;
        }
        if (right - left + 1 > bestLength) {
            bestLength = right - left + 1;
            bestStart = left + 1;
        }
    }
    printf("%d %d\n", bestLength, bestStart);
    return 0;
}
