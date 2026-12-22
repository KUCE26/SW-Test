## 언제 쓰나요
- "순서대로 출력" 이나 "순위" 라는 말이 나와요
- 같은 값일 때 무엇이 먼저인지 정해져 있어요
- 서로 다른 값의 개수나 가장 큰 값의 위치가 필요해요
- 8개 안팎의 것을 늘어놓는 모든 순서를 따져야 해요

## 기본 코드 틀
```cpp
sort(v.begin(), v.end());                  // 오름차순
sort(v.begin(), v.end(), greater<int>());  // 내림차순

sort(a.begin(), a.end(), [](const Item& x, const Item& y) {
    if (x.score != y.score) return x.score > y.score;
    return x.name < y.name;
});

auto it = max_element(v.begin(), v.end());
int pos = it - v.begin();
long long sum = accumulate(v.begin(), v.end(), 0LL);

sort(v.begin(), v.end());
v.erase(unique(v.begin(), v.end()), v.end());
```

## 자주 하는 실수
- 비교 함수에 `<=` 를 써서 실행 중에 멈추거나 순서가 이상해져요
- 정렬하지 않고 `unique` 를 불러 떨어져 있는 중복이 남아요
- `accumulate` 의 처음 값을 `0` 으로 두어 큰 합이 넘쳐요
- 정렬하지 않은 채 `next_permutation` 을 돌려 앞의 순서를 빠뜨려요
