// 두 개 고르기
for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++) { /* a[i], a[j] */ }

// 모든 부분집합 (n 은 20 이하)
for (int mask = 0; mask < (1 << n); mask++) {
    for (int i = 0; i < n; i++) {
        if (mask & (1 << i)) { /* i 번을 골랐어요 */ }
    }
}

// 모든 순서 (함수는 main 밖에, 처음에 오름차순이어야 해요)
int nextPermutation(int p[], int n) {
    int i = n - 2, j = n - 1;
    while (i >= 0 && p[i] >= p[i + 1]) i--;
    if (i < 0) return 0;  // 마지막 순서
    while (p[j] <= p[i]) j--;
    int t = p[i]; p[i] = p[j]; p[j] = t;
    for (int l = i + 1, r = n - 1; l < r; l++, r--) {
        t = p[l]; p[l] = p[r]; p[r] = t;
    }
    return 1;
}

int p[4] = {0, 1, 2, 3};
do {
    // p 순서대로 계산
} while (nextPermutation(p, 4));
