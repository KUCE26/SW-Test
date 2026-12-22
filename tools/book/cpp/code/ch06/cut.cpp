#include <algorithm>
#include <iostream>
#include <string>
using namespace std;

int main() {
//[sub
    string s = "background";
    cout << s.substr(0, 4) << "\n";  // 0번부터 4글자: back
    cout << s.substr(4) << "\n";     // 4번부터 끝까지: ground
    cout << s.substr(4, 100) << "\n";  // 넘치면 끝까지만: ground
//]
//[find
    size_t p = s.find("gro");
    cout << p << "\n";                   // 시작 위치 4
    if (s.find("sky") == string::npos) {
        cout << "no sky\n";              // 못 찾으면 npos
    }
    size_t q = s.find('d', p);           // p번부터 다시 찾기
    cout << q << "\n";                   // 9
//]
//[rev
    string t = s;                    // 복사본
    reverse(t.begin(), t.end());     // 뒤집기
    cout << t << "\n";               // dnuorgkcab
    sort(t.begin(), t.end());        // 글자를 순서대로
    cout << t << "\n";               // abcdgknoru
//]
    return 0;
}
