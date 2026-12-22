#include <iostream>
using namespace std;

int n, goal, a[30], rest[31];
int best = 1000000;
long long calls;
bool prune;

//[solve
void solve(int idx, int sum) {
    calls++;
    if (prune) {
        if (sum >= best) return;           // ① 더 나아질 수 없다
        if (sum + rest[idx] < goal) return; // ② 다 담아도 모자람
    }
    if (idx == n) {
        if (sum >= goal && sum < best) best = sum;
        return;
    }
    solve(idx + 1, sum + a[idx]);
    solve(idx + 1, sum);
}
//]

int main() {
    cin >> n >> goal;
    for (int i = 0; i < n; i++) cin >> a[i];
    for (int i = n - 1; i >= 0; i--) rest[i] = rest[i + 1] + a[i];
    for (int p = 0; p < 2; p++) {
        prune = p;
        best = 1000000;
        calls = 0;
        solve(0, 0);
        cout << best << " " << calls << "\n";
    }
}
