## 언제 쓰나요
- "가장 많이 고르기", "가장 적은 개수"인데 정렬하면 고를 순서가 보일 때
- 순서를 정해 합이나 끝나는 시각을 줄일 때
- 한 번 고른 것을 되돌릴 필요가 없다고 설명할 수 있을 때
- `N` 이 10만처럼 커서 모든 순서를 볼 수 없을 때

## 기본 코드 틀
```cpp
struct Item { int s, e; };
Item item[100005];

bool cmp(const Item &a, const Item &b) {
    if (a.e != b.e) return a.e < b.e;  // 첫째 기준
    return a.s < b.s;                  // 같으면 둘째 기준
}

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) cin >> item[i].s >> item[i].e;
    sort(item, item + n, cmp);
    int count = 0, last = 0;
    for (int i = 0; i < n; i++) {
        if (item[i].s >= last) {       // 고를 수 있으면 바로 고름
            count++;
            last = item[i].e;
        }
    }
    cout << count << "\n";
}
```

## 자주 하는 실수
- 정렬 기준을 잘못 골라요. 작은 반례를 만들어 먼저 확인해요
- C++ 의 비교 함수에서 `<=` 나 `>=` 를 써서 실행 오류가 나요
- C 와 C++ 에서 합이 `int` 범위를 넘는데 `long long` 을 쓰지 않아요
- 그리디가 안 되는 문제(동전 값이 제멋대로인 거스름돈 등)에 그리디를 써요
