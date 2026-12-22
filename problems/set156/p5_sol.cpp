#include <iostream>
#include <string>
using namespace std;

int main() {
    string s;
    cin >> s;
    int cnt[26] = {0};
    for (char ch : s) cnt[ch - 'a']++;  // 'a' 는 0번 칸

    int best = 0;
    for (int i = 1; i < 26; i++) {
        if (cnt[i] > cnt[best]) best = i;  // 클 때만 바꿔요
    }
    cout << char('a' + best) << " " << cnt[best] << "\n";
    return 0;
}
