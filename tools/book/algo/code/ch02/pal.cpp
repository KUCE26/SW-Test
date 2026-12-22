#include <iostream>
#include <string>
using namespace std;

int main() {
    int k;
    cin >> k;
    //[all
    int cnt = 0, first = -1;
    for (int x = 100; x <= 999; x++) {      // 세 자리 수 전부
        if (x % k != 0) continue;
        string s = to_string(x);            // 자릿수를 글자로
        if (s[0] != s[2]) continue;         // 거꾸로 읽어도 같은가
        cnt++;
        if (first == -1) first = x;
    }
    cout << cnt << " " << first << "\n";
    //]
}
