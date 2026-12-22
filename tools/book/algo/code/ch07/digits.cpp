#include <iostream>
using namespace std;

int len, target, pick[10];

//[solve
void solve(int depth, int sum) {
    if (depth == len) {
        if (sum != target) return;
        for (int i = 0; i < len; i++) cout << pick[i];
        cout << "\n";
        return;
    }
    for (int d = 1; d <= 3; d++) {     // used 검사가 없다
        pick[depth] = d;               // 덮어쓰므로 되돌림 불필요
        solve(depth + 1, sum + d);
    }
}
//]

int main() {
    cin >> len >> target;
    solve(0, 0);
}
