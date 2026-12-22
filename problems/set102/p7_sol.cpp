#include <iostream>
#include <string>
using namespace std;

int main() {
    string p;
    int k;
    cin >> p >> k;
    int low = 1;
    for (int i = 1; i < (int)p.size(); i++) low *= 10;  // 같은 길이의 가장 작은 수

    int count = 0, first = -1;
    for (int x = low; x < low * 10; x++) {
        if (x % k != 0) continue;
        string s = to_string(x);
        bool ok = true;
        for (int i = 0; i < (int)p.size(); i++) {
            if (p[i] != '?' && p[i] != s[i]) ok = false;  // 남아 있는 숫자와 일치
            if (i > 0 && s[i] == s[i - 1]) ok = false;  // 이웃한 자리는 달라야 해요
        }
        if (ok) {
            count++;
            if (first == -1) first = x;  // 작은 수부터 보므로 처음 것
        }
    }
    cout << count << " " << first << "\n";
    return 0;
}
