#include <iostream>
#include <string>
using namespace std;

//[step
// 이웃이 하나라도 켜져 있으면 다음 순간 켜진다
string step(const string& now) {
    int n = now.size();
    string next = now;                  // 옛 판은 읽기만 한다
    for (int i = 0; i < n; i++) {
        bool left = i > 0 && now[i - 1] == '#';
        bool right = i + 1 < n && now[i + 1] == '#';
        if (left || right) next[i] = '#';   // 새 판에만 쓴다
    }
    return next;
}
//]

int main() {
    string s;
    int t;
    cin >> s >> t;
    //[loop
    for (int i = 0; i < t; i++) {
        s = step(s);                    // 판 바꿔 끼우기
        cout << s << "\n";
    }
    //]
}
