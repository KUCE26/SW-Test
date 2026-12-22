#include <cstdlib>
#include <iostream>
using namespace std;

int n, col[12], ways;
bool used[12];

//[ok
bool ok(int r, int c) {        // r행 c열에 놓아도 되는가
    if (used[c]) return false;             // 같은 열
    if (r > 0 && abs(col[r - 1] - c) == 1) // 윗줄 말과 대각선
        return false;
    return true;
}
//]

//[solve
void solve(int r) {            // r행에 말 하나를 놓는다
    if (r == n) {
        for (int i = 0; i < n; i++) cout << col[i] + 1;
        cout << "\n";
        ways++;
        return;
    }
    for (int c = 0; c < n; c++) {
        if (!ok(r, c)) continue;
        used[c] = true;
        col[r] = c;
        solve(r + 1);
        used[c] = false;
    }
}
//]

int main() {
    cin >> n;
    solve(0);
    cout << ways << "\n";
}
