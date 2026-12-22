#include <iostream>
using namespace std;

int main() {
    int n, k;
    int a[30][30];
    cin >> n >> k;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            cin >> a[i][j];

    int best = -10000000, br = 0, bc = 0;
    for (int r = 0; r + k <= n; r++) {  // 구역이 밖으로 안 나가는 시작점만
        for (int c = 0; c + k <= n; c++) {
            int sum = 0;
            for (int i = r; i < r + k; i++)
                for (int j = c; j < c + k; j++)
                    sum += a[i][j];
            if (sum > best) {  // 동점이면 먼저 찾은 곳 유지
                best = sum;
                br = r + 1;
                bc = c + 1;
            }
        }
    }
    cout << best << "\n" << br << " " << bc << "\n";
    return 0;
}
