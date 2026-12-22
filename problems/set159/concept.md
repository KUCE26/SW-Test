## 언제 쓰나요
- 가장 최근 것을 먼저 처리하면 stack, 먼저 온 것을 먼저 처리하면 queue 예요
- 「가장 작은 것을 반복해서 꺼낸다」면 priority_queue 예요
- 중복 없이 모으거나 있는지 자주 물으면 set 이에요
- 이름마다 값을 모으거나 세면 map 이에요

## 기본 코드 틀
```cpp
stack<int> st;    st.push(x); st.top();   st.pop();
queue<int> q;     q.push(x);  q.front();  q.pop();
deque<int> d;     d.push_front(x);        d.push_back(x);

priority_queue<int> big;                              // 큰 것 먼저
priority_queue<int, vector<int>, greater<int>> small; // 작은 것 먼저

set<int> s;       s.insert(x); s.erase(x);
if (s.count(x)) { /* 있어요 */ }

map<string, int> m;
m[name]++;                       // 없으면 0에서 시작
for (const auto& [k, v] : m) { } // 키 순서
```

## 자주 하는 실수
- 빈 그릇에서 `top()`, `front()` 를 읽어요
- `pop()` 이 값을 돌려준다고 생각해요
- 있는지 확인하려고 `m[key]` 를 읽어 없던 키가 생겨요
- `priority_queue` 가 작은 것부터 나온다고 착각해요
