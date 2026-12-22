#include <iostream>
using namespace std;

// 앞의 네 개는 십자, 뒤의 네 개는 X자
int dr[8] = {-1, 1, 0, 0, -1, -1, 1, 1};
int dc[8] = {0, 0, -1, 1, -1, 1, -1, 1};

int main() {
    int n, k, cost;
    int a[20][20];
    cin >> n >> k >> cost;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < n; j++)
            cin >> a[i][j];

    int best = -1000000, bl = 0, br = 0, bc = 0;
    char shape = '+';
    // 동점 규칙의 순서대로 반복: L, 모양, 행, 열
    for (int len = 1; len <= k; len++) {
        for (int s = 0; s < 2; s++) {
            for (int r = len; r < n - len; r++) {  // 팔이 안 나가는 중심만
                for (int c = len; c < n - len; c++) {
                    int sum = a[r][c];
                    for (int d = s * 4; d < s * 4 + 4; d++)
                        for (int t = 1; t <= len; t++)
                            sum += a[r + dr[d] * t][c + dc[d] * t];
                    int profit = sum - cost * len;
                    if (profit > best) {  // 클 때만 갱신
                        best = profit;
                        shape = (s == 0) ? '+' : 'X';
                        bl = len;
                        br = r + 1;
                        bc = c + 1;
                    }
                }
            }
        }
    }
    cout << best << " " << shape << " " << bl << " " << br << " " << bc << "\n";
    return 0;
}
