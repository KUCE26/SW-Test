#include <iostream>
#include <map>
#include <string>
using namespace std;

int main() {
//[main
    int n;
    cin >> n;
    map<string, int> cnt;
    for (int i = 0; i < n; i++) {
        string w;
        cin >> w;
        cnt[w]++;
    }
    for (const auto& [word, c] : cnt) {
        cout << word << " " << c << "\n";
    }
//]
    return 0;
}
