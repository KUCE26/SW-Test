#include <algorithm>
#include <iostream>
using namespace std;

int main() {
    int n, m, rowCost, colCost;
    int a[10][20];
    cin >> n >> m >> rowCost >> colCost;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            cin >> a[i][j];

    int best = -1000000;
    for (int mask = 0; mask < (1 << n); mask++) {  // 뒤집을 행을 먼저 정해요
        int score = 0;
        for (int i = 0; i < n; i++)
            if (mask & (1 << i)) score -= rowCost;
        for (int j = 0; j < m; j++) {
            int sum = 0;
            for (int i = 0; i < n; i++) {
                if (mask & (1 << i)) sum -= a[i][j];
                else sum += a[i][j];
            }
            score += max(sum, -sum - colCost);  // 열마다 따로 더 좋은 쪽
        }
        best = max(best, score);
    }
    cout << best << "\n";
    return 0;
}
