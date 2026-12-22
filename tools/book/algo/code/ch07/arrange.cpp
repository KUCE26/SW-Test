#include <iostream>
#include <string>
using namespace std;

int k;
string items, line;
bool used[10];

//[solve
void solve() {
    if ((int)line.size() == k) {   // 다 골랐다
        cout << line << "\n";
        return;
    }
    for (int i = 0; i < (int)items.size(); i++) {
        if (used[i]) continue;     // 이미 줄에 있다
        used[i] = true;            // ① 고른다
        line.push_back(items[i]);
        solve();                   // ② 들어간다
        line.pop_back();           // ③ 되돌린다
        used[i] = false;
    }
}
//]

int main() {
    cin >> items >> k;
    solve();
}
