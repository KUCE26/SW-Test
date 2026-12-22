#include <cstdlib>
#include <iostream>
using namespace std;

int main() {
    int n, m;
    int load[16], x[40], y[40];
    cin >> n >> m;
    for (int i = 0; i < n; i++) cin >> load[i];
    for (int i = 0; i < m; i++) {
        cin >> x[i] >> y[i];
        x[i]--;
        y[i]--;
    }

    int best = -1;
    for (int mask = 0; mask < (1 << n); mask++) {  // 켜진 비트가 첫째 랙
        int count = 0, diff = 0;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) {
                count++;
                diff += load[i];
            } else {
                diff -= load[i];
            }
        }
        if (count != n / 2) continue;  // 정확히 반씩
        bool ok = true;
        for (int i = 0; i < m; i++) {
            if (((mask >> x[i]) & 1) == ((mask >> y[i]) & 1)) ok = false;  // 충돌 쌍이 같은 랙
        }
        if (ok && (best == -1 || abs(diff) < best)) best = abs(diff);
    }
    cout << best << "\n";
    return 0;
}
