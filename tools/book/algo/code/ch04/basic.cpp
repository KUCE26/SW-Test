#include <iostream>
#include <stack>
using namespace std;

int main() {
    //[use
    stack<int> st;
    st.push(3);                    // 아래부터 3
    st.push(8);                    // 그 위에 8
    st.push(5);                    // 맨 위는 5
    cout << st.top() << "\n";      // 5 (보기만 한다)
    st.pop();                      // 5를 버린다
    cout << st.top() << "\n";      // 8
    cout << st.size() << "\n";     // 2
    while (!st.empty()) {          // 빌 때까지
        int x = st.top();          // ① 먼저 복사하고
        st.pop();                  // ② 그다음 꺼낸다
        cout << x << " ";
    }
    cout << "\n";
    //]
}
