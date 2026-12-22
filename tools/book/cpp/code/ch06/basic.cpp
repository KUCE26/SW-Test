#include <iostream>
#include <string>
using namespace std;

int main() {
//[make
    string a = "data";
    string b = "base";
    string c = a + b;            // 이어 붙인 새 문자열
    c += 's';                    // 끝에 글자 하나
    c += " on disk";            // 끝에 문자열
    cout << c << "\n";           // databases on disk
    cout << c.size() << "\n";    // 글자 수 17
    cout << c[0] << c[4] << "\n";  // db
//]
//[comp
    if (a == "data") cout << "same\n";      // 내용을 견준다
    if (b < a) cout << "base first\n";      // 사전 순서
    string x = "10", y = "9";
    if (x < y) cout << "10 < 9\n";         // 글자끼리 견준다
//]
    return 0;
}
