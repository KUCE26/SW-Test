#include <iostream>
#include <string>
using namespace std;

int k;
string items, team;

//[solve
void solve(int start) {        // start 번부터만 고를 수 있다
    if ((int)team.size() == k) {
        cout << team << " ";
        return;
    }
    for (int i = start; i < (int)items.size(); i++) {
        team.push_back(items[i]);
        solve(i + 1);          // 다음은 i 뒤에서만
        team.pop_back();
    }
}
//]

int main() {
    cin >> items >> k;
    solve(0);
    cout << "\n";
}
