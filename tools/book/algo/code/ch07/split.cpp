#include <algorithm>
#include <cstdlib>
#include <iostream>
using namespace std;

int n, a[20], total, best;

//[solve
void solve(int idx, int mine) {    // mine: 첫째 팀의 합
    if (idx == n) {
        best = min(best, abs(total - 2 * mine));
        return;
    }
    solve(idx + 1, mine + a[idx]); // idx번을 첫째 팀에
    solve(idx + 1, mine);          // idx번을 둘째 팀에
}
//]

int main() {
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        total += a[i];
    }
    best = total;
    solve(0, 0);
    cout << best << "\n";
}
