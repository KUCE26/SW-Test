#include <iostream>
#include <map>
#include <string>
using namespace std;

int main() {
    int n;
    cin >> n;
    map<string, int> cnt;
    for (int i = 0; i < n; i++) {
        string name;
        cin >> name;
        cnt[name]++;  // 처음 보는 이름은 0에서 시작
    }
    for (const auto& [name, c] : cnt) {
        cout << name << " " << c << "\n";
    }
    cout << cnt.size() << "\n";
    return 0;
}
