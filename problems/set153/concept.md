## 언제 쓰나요
- 명령 글자에 따라 다른 일을 해요
- 어떤 값을 만나면 그만두거나 건너뛰어요
- 모든 쌍을 살펴보고 처음 찾은 것에서 멈춰요
- 배열의 모든 칸을 처음부터 끝까지 봐요

## 기본 코드 틀
```cpp
bool found = false;
for (int i = 0; i < n && !found; i++) {
    for (int j = i + 1; j < n; j++) {
        if (a[i] + a[j] != target) continue;  // 건너뛰기
        cout << i << " " << j << "\n";
        found = true;
        break;                                // 안쪽만 끝나요
    }
}
if (!found) cout << "none\n";

for (int& x : a) x *= 2;                      // 칸을 바꿔요
```

## 자주 하는 실수
- `case` 끝의 `break` 를 빠뜨려 다음 경우까지 실행해요
- `break` 하나로 이중 반복이 모두 끝난다고 생각해요
- 배열을 바꾸려는데 `int x :` 로 복사본만 바꿔요
- 테스트마다 다시 0 이 되어야 할 값을 밖에서 선언해요
