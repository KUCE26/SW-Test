#include <iostream>
#include <string>
using namespace std;

//[solve
int cnt[26];                       // 전역: 처음에는 모두 0

void solve() {
    for (int i = 0; i < 26; i++) cnt[i] = 0;   // 매번 비우기
    string s;
    cin >> s;
    int best = 1, len = 1;         // 글자 하나도 길이 1
    for (int i = 0; i < (int)s.size(); i++) {
        cnt[s[i] - 'a']++;         // 글자별 개수
        if (i == 0) continue;
        len = (s[i] == s[i - 1]) ? len + 1 : 1;
        if (len > best) best = len;
    }
    int kinds = 0;
    for (int i = 0; i < 26; i++)
        if (cnt[i] > 0) kinds++;
    cout << best << " " << kinds << "\n";
}
//]

//[main
int main() {
    int t;
    cin >> t;
    for (int tc = 1; tc <= t; tc++) {
        cout << "#" << tc << " ";
        solve();
    }
}
//]
