## 언제 쓰나요
- 이름과 점수, 행과 열처럼 값이 짝을 이뤄 들어와요
- 좌표를 목록이나 큐에 담아야 해요
- 점수가 같으면 무엇이 먼저인지 여러 기준이 주어져요
- 함수가 값을 두 개 이상 돌려줘야 해요

## 기본 코드 틀
```cpp
struct Item {
    string name;
    int score;
};

vector<Item> v(n);
for (Item& x : v) cin >> x.name >> x.score;

pair<int, int> p = {2, 3};     // (행, 열)
auto [r, c] = p;               // 두 변수로 풀기

// (점수, -번호) 가 큰 것: 점수 큰 것, 같으면 번호 작은 것
pair<int, int> best = {-1000000, 0};
for (int i = 0; i < n; i++) {
    pair<int, int> now = {v[i].score, -i};
    if (now > best) best = now;
}
```

## 자주 하는 실수
- `struct` 정의 끝의 `;` 을 빠뜨려요
- 함수에 값으로 넘긴 구조체를 고치고 원본이 바뀌길 기대해요
- `auto [a, b]` 는 복사라서 바꿔도 원본이 그대로예요
- 동점 기준의 방향을 거꾸로 적어요
