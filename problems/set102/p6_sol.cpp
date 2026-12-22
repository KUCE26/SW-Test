#include <cstdlib>
#include <iostream>
using namespace std;

int main() {
    int n, m;
    int power[16], x[40], y[40];
    cin >> n >> m;
    for (int i = 0; i < n; i++) cin >> power[i];
    for (int i = 0; i < m; i++) {
        cin >> x[i] >> y[i];
        x[i]--;
        y[i]--;
    }

    int best = -1;
    for (int mask = 0; mask < (1 << n); mask++) {  // 켜진 비트가 첫째 편
        int count = 0, diff = 0;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) {
                count++;
                diff += power[i];
            } else {
                diff -= power[i];
            }
        }
        if (count != n / 2) continue;  // 정확히 반씩
        bool ok = true;
        for (int i = 0; i < m; i++) {
            if (((mask >> x[i]) & 1) == ((mask >> y[i]) & 1)) ok = false;  // 앙숙이 같은 편
        }
        if (ok && (best == -1 || abs(diff) < best)) best = abs(diff);
    }
    cout << best << "\n";
    return 0;
}
