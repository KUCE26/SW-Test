#include <cstdlib>
#include <iostream>
using namespace std;

int main() {
    int n, t;
    int a[50];
    cin >> n >> t;
    for (int i = 0; i < n; i++) cin >> a[i];

    int best = a[0] + a[1] + a[2];
    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            for (int k = j + 1; k < n; k++) {
                int sum = a[i] + a[j] + a[k];
                int diff = abs(sum - t), old = abs(best - t);
                // 더 가깝거나, 똑같이 가까우면 작은 합
                if (diff < old || (diff == old && sum < best)) best = sum;
            }
        }
    }
    cout << best << "\n";
    return 0;
}
