#include <iostream>
#include <string>
using namespace std;

int main() {
    string s;
    cin >> s;
    int sum = 0;
    for (char ch : s) {
        sum += ch - '0';  // 문자를 숫자로
    }
    cout << sum << "\n";
    return 0;
}
