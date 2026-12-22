#include <iostream>
#include <stack>
#include <string>
using namespace std;

int main() {
    string s;
    cin >> s;
    //[scan
    stack<int> open;               // 아직 짝이 없는 '(' 의 자리
    for (int i = 0; i < (int)s.size(); i++) {
        if (s[i] == '(') {
            open.push(i + 1);
            continue;
        }
        if (open.empty()) {        // 닫는데 열린 것이 없다
            cout << "bad " << i + 1 << "\n";
            return 0;
        }
        cout << open.top() << " " << i + 1 << "\n";
        open.pop();
    }
    if (!open.empty())             // 끝났는데 남은 '(' 가 있다
        cout << "bad " << open.top() << "\n";
    //]
}
