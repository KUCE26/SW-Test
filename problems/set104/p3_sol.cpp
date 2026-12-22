#include <iostream>
#include <string>
using namespace std;

int main() {
    string s;
    cin >> s;
    string st;  // 문자열을 스택처럼 사용
    for (char c : s) {
        if (!st.empty() && st.back() == c) st.pop_back();  // 같은 글자가 붙으면 둘 다 지워요
        else st.push_back(c);
    }
    if (st.empty()) cout << "EMPTY\n";
    else cout << st << "\n";
    return 0;
}
