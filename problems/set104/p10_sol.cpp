#include <iostream>
#include <stack>
#include <string>
using namespace std;

stack<long long> num;
stack<char> op;

int level(char c) {
    if (c == '*' || c == '/') return 2;
    if (c == '+' || c == '-') return 1;
    return 0;  // 여는 괄호
}

bool calc() {  // 맨 위 기호 하나 계산
    char c = op.top(); op.pop();
    long long b = num.top(); num.pop();
    long long a = num.top(); num.pop();
    if (c == '/' && b == 0) return false;
    if (c == '+') num.push(a + b);
    else if (c == '-') num.push(a - b);
    else if (c == '*') num.push(a * b);
    else num.push(a / b);
    return true;
}

bool solve(const string& s) {
    for (int i = 0; i < (int)s.size(); i++) {
        char c = s[i];
        if (c >= '0' && c <= '9') {
            long long x = 0;
            while (i < (int)s.size() && s[i] >= '0' && s[i] <= '9') x = x * 10 + (s[i++] - '0');
            i--;
            num.push(x);
        } else if (c == '(' || c == '[' || c == '{') {
            op.push(c);
        } else if (c == ')' || c == ']' || c == '}') {
            while (!op.empty() && level(op.top()) > 0)
                if (!calc()) return false;
            char open = '(';
            if (c == ']') open = '[';
            if (c == '}') open = '{';
            if (op.empty() || op.top() != open) return false;
            op.pop();
        } else {
            while (!op.empty() && level(op.top()) >= level(c))  // 같은 순위는 왼쪽부터
                if (!calc()) return false;
            op.push(c);
        }
    }
    while (!op.empty()) {
        if (level(op.top()) == 0) return false;  // 닫히지 않은 괄호
        if (!calc()) return false;
    }
    return true;
}

int main() {
    string s;
    cin >> s;
    if (solve(s)) cout << num.top() << "\n";
    else cout << "ERROR\n";
    return 0;
}
