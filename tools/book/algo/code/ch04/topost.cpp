#include <iostream>
#include <stack>
#include <string>
using namespace std;

//[rank
int rankOf(char op) {          // 클수록 먼저 계산한다
    if (op == '*' || op == '/') return 2;
    if (op == '+' || op == '-') return 1;
    return 0;                  // '(' 는 가장 낮게 둔다
}
//]

int main() {
    string s, out;
    cin >> s;
    stack<char> op;
    //[loop
    for (char ch : s) {
        if (ch >= '0' && ch <= '9') {
            out += ch;                     // 수는 바로 적는다
        } else if (ch == '(') {
            op.push(ch);
        } else if (ch == ')') {
            while (op.top() != '(') {      // 여는 괄호까지 꺼낸다
                out += op.top();
                op.pop();
            }
            op.pop();                      // '(' 는 버린다
        } else {
            while (!op.empty() && rankOf(op.top()) >= rankOf(ch)) {
                out += op.top();           // 먼저 할 것을 내보냄
                op.pop();
            }
            op.push(ch);
        }
    }
    while (!op.empty()) {                  // 남은 기호 처리
        out += op.top();
        op.pop();
    }
    //]
    cout << out << "\n";
}
