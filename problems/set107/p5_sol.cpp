#include <iostream>
using namespace std;

int n, k;
int coin[25];
int best = 100;  // 동전 수보다 큰 값

void solve(int idx, int sum, int cnt) {
    if (sum > k || cnt >= best) return;  // 가지치기
    if (sum == k) {
        best = cnt;
        return;
    }
    if (idx == n) return;
    solve(idx + 1, sum + coin[idx], cnt + 1);
    solve(idx + 1, sum, cnt);
}

int main() {
    cin >> n >> k;
    for (int i = 0; i < n; i++) cin >> coin[i];
    solve(0, 0, 0);
    if (best == 100) cout << -1 << "\n";
    else cout << best << "\n";
    return 0;
}
