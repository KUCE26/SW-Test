## 언제 쓰나요
- 정렬돼 있거나 정렬해도 되는 수들에서 값을 여러 번 찾을 때
- 「연속한 구간」의 합 · 길이 · 종류를 묻는데 N 이 10만 이상일 때
- 「~할 수 있는 가장 큰 값」처럼 답을 하나 정하면 되는지 안 되는지 바로 확인할 수 있을 때

## 기본 코드 틀
```cpp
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
    while (/* 조건이 깨짐 */ false) {
        // a[left] 를 빼고
        left++;
    }
    // 지금 구간 [left, right] 로 답 갱신
}
```

## 자주 하는 실수
- `low = mid` 처럼 써서 범위가 줄지 않아 끝나지 않아요
- 정렬하지 않은 배열에서 이분 탐색을 해요
- C 와 C++ 에서 합이 `int` 를 넘는데 `long long` 을 안 써요
- 구간에서 뺀 값의 개수가 0 이 됐는데 종류 수를 줄이지 않아요
