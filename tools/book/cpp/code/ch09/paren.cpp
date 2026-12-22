#include <iostream>
#include <stack>
#include <string>
using namespace std;

int main() {
//[main
    string s;
    cin >> s;
    stack<char> st;
    bool ok = true;
    for (char ch : s) {
        if (ch == '(') {
            st.push(ch);
        } else if (st.empty()) {   // 짝 없는 닫는 괄호
            ok = false;
            break;
        } else {
            st.pop();
        }
    }
    if (!st.empty()) ok = false;   // 남은 여는 괄호
    cout << (ok ? "YES" : "NO") << "\n";
//]
    return 0;
}
