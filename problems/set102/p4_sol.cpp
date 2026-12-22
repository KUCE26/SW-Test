#include <iostream>
using namespace std;

int main() {
    int n, w, s;
    int weight[15], sweet[15];
    cin >> n >> w >> s;
    for (int i = 0; i < n; i++) cin >> weight[i] >> sweet[i];

    int count = 0;
    for (int mask = 1; mask < (1 << n); mask++) {  // 1부터: 빈 바구니 제외
        int ws = 0, ss = 0;
        for (int i = 0; i < n; i++) {
            if (mask & (1 << i)) {
                ws += weight[i];
                ss += sweet[i];
            }
        }
        if (ws <= w && ss >= s) count++;  // 두 조건을 모두 만족
    }
    cout << count << "\n";
    return 0;
}
