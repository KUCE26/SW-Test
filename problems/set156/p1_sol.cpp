#include <iostream>
#include <string>
using namespace std;

int main() {
    string name;
    cin >> name;

    string msg = "Hello, ";
    msg += name;  // 끝에 문자열을 붙여요
    msg += '!';   // 끝에 글자 하나를 붙여요

    cout << msg << "\n";
    cout << name.size() << "\n";
    cout << name[0] << name[name.size() - 1] << "\n";
    return 0;
}
