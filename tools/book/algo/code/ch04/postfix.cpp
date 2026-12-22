#include <iostream>
#include <stack>
#include <string>
using namespace std;

int main() {
    string s;                      // 한 자리 수와 + - * 로 된 후위식
    cin >> s;
    //[loop
    stack<int> st;
    for (char ch : s) {
        if (ch >= '0' && ch <= '9') {
            st.push(ch - '0');     // 수는 쌓는다
            continue;
        }
        int b = st.top(); st.pop();    // 먼저 꺼낸 것이 오른쪽
        int a = st.top(); st.pop();    // 나중 것이 왼쪽
        if (ch == '+') st.push(a + b);
        if (ch == '-') st.push(a - b);
        if (ch == '*') st.push(a * b);
    }
    cout << st.top() << "\n";
    //]
}
