## 언제 쓰나요
- "가장 최근 것부터", "되돌리기", "괄호의 짝", "바로 앞의 것과 비교" 같은 말이 나오면 스택
- "먼저 온 순서대로", "맨 앞을 맨 뒤로", "대기 줄"이 나오면 큐
- "오른쪽에서 처음 만나는 더 큰 값"이면 단조 스택
- "창문이 한 칸씩 움직이며 최솟값·최댓값"이면 덱(`deque`)

## 기본 코드 틀
```cpp
#include <stack>
#include <queue>
using namespace std;

int main() {
    stack<int> st;
    st.push(1);              // 위에 쌓기
    if (!st.empty()) {
        int top = st.top();  // 맨 위 보기
        st.pop();            // 맨 위 버리기
    }

    queue<int> q;
    q.push(1);               // 뒤에 줄 서기
    while (!q.empty()) {
        int front = q.front();  // 맨 앞 보기
        q.pop();                // 맨 앞 내보내기
    }
    return 0;
}
```

## 자주 하는 실수
- 비어 있는데 `top()`, `front()`, `pop()` 을 부르기
- `pop()` 이 값을 돌려준다고 착각하기 (먼저 `top()` 이나 `front()` 로 복사해요)
- 뺄셈·나눗셈에서 나중에 꺼낸 값과 먼저 꺼낸 값의 순서를 바꾸기
- 입력이 끝난 뒤 스택에 남은 것을 처리하지 않기
