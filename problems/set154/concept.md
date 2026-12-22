## 언제 쓰나요
- 같은 계산을 여러 번 해요
- 「이것이 조건에 맞는가」를 따로 확인해요
- 함수 안에서 바깥 변수를 바꿔야 해요
- 같은 모양의 더 작은 문제로 줄어들어요

## 기본 코드 틀
```cpp
bool check(int x) {                 // 확인하는 함수
    if (x < 2) return false;
    return true;
}

void update(int& value, int add) {  // 바깥 값을 바꿔요
    value += add;
}

int gcd(int a, int b) {             // 재귀
    if (b == 0) return a;           // 끝나는 조건
    return gcd(b, a % b);
}
```

## 자주 하는 실수
- `&` 를 빠뜨려 복사본만 바꿔요
- 어떤 경로에서 `return` 을 빠뜨려요
- 재귀의 끝나는 조건이 없어요
- 함수를 부르는 줄보다 아래에 정의하고 선언을 빠뜨려요
