#include <cctype>
#include <iostream>
#include <string>
using namespace std;

int main() {
//[digit
    string s = "4071";
    int sum = 0;
    for (char ch : s) {
        sum += ch - '0';          // '4' - '0' 은 4
    }
    cout << sum << "\n";          // 12
//]
//[conv
    int n = stoi(s);              // 문자열을 int 로
    long long big = stoll("9000000000");  // long long 으로
    string t = to_string(n + 1);  // 수를 문자열로
    cout << n + 1 << " " << big << "\n";  // 4072 9000000000
    cout << t + "!" << "\n";      // 4072!
//]
//[case
    string w = "Code2";
    for (char& ch : w) {
        if (islower(ch)) ch = toupper(ch);
        else if (isupper(ch)) ch = tolower(ch);
    }
    cout << w << "\n";            // cODE2
    cout << char('a' + 2) << "\n";  // c
//]
    return 0;
}
