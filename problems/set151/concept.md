## 언제 쓰나요
- 입력을 읽고 답을 출력하는 모든 문제에서 써요
- 첫 줄에 테스트 개수 `T` 가 주어지고 `#1`, `#2` 처럼 답을 내요
- 입력의 끝까지 읽거나, 공백이 있는 한 줄을 통째로 읽어요

## 기본 코드 틀
```cpp
#include <iostream>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    for (int tc = 1; tc <= t; tc++) {
        int n;
        cin >> n;
        // 이번 테스트를 읽고 계산
        cout << "#" << tc << " " << n << "\n";
    }
    return 0;
}
```

## 자주 하는 실수
- `cin >>` 다음에 바로 `getline` 을 써서 빈 줄을 읽어요
- 테스트마다 새로 0 이 되어야 할 변수를 반복문 밖에서 한 번만 만들어요
- 출력 사이의 공백을 빠뜨려 수가 붙어 나와요
