#include <cctype>
#include <iostream>
#include <string>
using namespace std;

int main() {
    string s;
    getline(cin, s);  // 빈칸까지 한 줄
    int changed = 0;
    for (char& ch : s) {
        if (islower(ch)) {
            ch = toupper(ch);
            changed++;
        } else if (isupper(ch)) {
            ch = tolower(ch);
            changed++;
        }
    }
    cout << s << "\n" << changed << "\n";
    return 0;
}
