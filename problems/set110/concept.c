// 1) 답을 이분 탐색: ok(x) 가 참, 참, 참, 거짓, 거짓 꼴일 때 마지막 참 찾기
long long low = 0, high = 1000000000, answer = -1;
while (low <= high) {
    long long mid = (low + high) / 2;
    if (ok(mid)) {
        answer = mid;      // 일단 기억하고 더 큰 쪽 보기
        low = mid + 1;
    } else {
        high = mid - 1;
    }
}
// 2) 투 포인터: 오른쪽 끝을 늘리고, 조건이 깨지면 왼쪽 끝 당기기
int left = 0;
for (int right = 0; right < n; right++) {
    // a[right] 를 구간에 넣기
    while (/* 조건이 깨짐 */ 0) {
        // a[left] 를 빼고
        left++;
    }
    // 지금 구간 [left, right] 로 답 갱신
}
// 3) x 이상인 첫 자리 (C 는 직접 써요, main 밖에)
int lowerBound(const int a[], int n, int x) {
    int low = 0, high = n;
    while (low < high) {
        int mid = (low + high) / 2;
        if (a[mid] < x) low = mid + 1;
        else high = mid;
    }
    return low;
}
