## 언제 쓰나요
- 수 `n` 개나 `n`×`m` 격자를 저장해요
- 담을 개수를 미리 몰라서 뒤에 붙여요
- 일부를 빼고 남은 것만 순서대로 써요

## 기본 코드 틀
```cpp
int n, m;
cin >> n >> m;
vector<vector<int>> g(n, vector<int>(m, 0));
for (int r = 0; r < n; r++)
    for (int c = 0; c < m; c++)
        cin >> g[r][c];

vector<int> keep;                       // 골라 담기
for (int r = 0; r < n; r++)
    if (g[r][0] > 0) keep.push_back(r);

for (int i = 0; i < (int)keep.size(); i++)
    cout << keep[i] << " ";
```

## 자주 하는 실수
- 빈 vector 의 `back()` 이나 `v[0]` 을 읽어요
- `n` 과 `m` 의 자리를 바꿔 만들어요
- 함수에서 `&` 없이 받아 바꾼 것이 사라져요
- 돌면서 `erase` 해 다음 칸을 건너뛰어요
