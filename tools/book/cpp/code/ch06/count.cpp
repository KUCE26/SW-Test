#include <iostream>
#include <string>
using namespace std;

int main() {
//[main
    string s;
    cin >> s;
    int cnt[26] = {0};            // a ~ z 의 개수
    for (char ch : s) {
        cnt[ch - 'a']++;          // 'a' 는 0, 'b' 는 1
    }
    for (int i = 0; i < 26; i++) {
        if (cnt[i] == 0) continue;
        cout << char('a' + i) << cnt[i];
    }
    cout << "\n";
//]
    return 0;
}
