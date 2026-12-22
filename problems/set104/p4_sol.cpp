#include <iostream>
#include <stack>
#include <string>
#include <utility>
using namespace std;

int main() {
    int n;
    cin >> n;
    string text;
    stack<pair<char, char>> history;  // (한 일, 글자)
    for (int i = 0; i < n; i++) {
        char cmd;
        cin >> cmd;
        if (cmd == 'W') {
            char c;
            cin >> c;
            text.push_back(c);
            history.push({'W', c});
        } else if (cmd == 'D') {
            if (text.empty()) continue;  // 바뀐 것이 없으면 기록하지 않아요
            history.push({'D', text.back()});
            text.pop_back();
        } else {
            if (history.empty()) continue;
            pair<char, char> last = history.top();
            history.pop();
            if (last.first == 'W') text.pop_back();
            else text.push_back(last.second);
        }
    }
    if (text.empty()) cout << "EMPTY\n";
    else cout << text << "\n";
    return 0;
}
