#include <iostream>
#include <string>
using namespace std;

int main() {
    string s;
    cin >> s;

    size_t p = s.find("key");  // 처음 나오는 위치
    if (p == string::npos) {
        cout << "none\n";  // 못 찾음
    } else {
        string rest = s.substr(0, p) + s.substr(p + 3);
        if (rest.empty()) rest = "empty";
        cout << p << "\n" << rest << "\n";
    }
    return 0;
}
