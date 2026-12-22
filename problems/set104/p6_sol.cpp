#include <iostream>
#include <stack>
#include <string>
using namespace std;

int main() {
    int n;
    cin >> n;
    stack<long long> st;
    for (int i = 0; i < n; i++) {
        string t;
        cin >> t;
        if (t == "+" || t == "-" || t == "*" || t == "/") {
            if (st.size() < 2) {
                cout << "ERROR\n";
                return 0;
            }
            long long b = st.top(); st.pop();  // 먼저 꺼낸 값이 오른쪽
            long long a = st.top(); st.pop();
            if (t == "/" && b == 0) {
                cout << "ERROR\n";
                return 0;
            }
            if (t == "+") st.push(a + b);
            else if (t == "-") st.push(a - b);
            else if (t == "*") st.push(a * b);
            else st.push(a / b);
        } else {
            st.push(stoi(t));
        }
    }
    if (st.size() != 1) cout << "ERROR\n";
    else cout << st.top() << "\n";
    return 0;
}
