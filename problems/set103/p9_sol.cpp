#include <algorithm>
#include <iostream>
using namespace std;

int dr[4] = {-1, 1, 0, 0};
int dc[4] = {0, 0, -1, 1};

int main() {
    int n, m, t, d, e, s, p;
    int a[10][10], pr[5], pc[5];
    cin >> n >> m >> t >> d >> e >> s >> p;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            cin >> a[i][j];
    for (int i = 0; i < p; i++) cin >> pr[i] >> pc[i];

    while (t--) {
        for (int i = 0; i < p; i++) a[pr[i] - 1][pc[i] - 1] += s;  // 1) 누출
        int change[10][10] = {};  // 2) 확산: 변화량만 따로 모으기
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < m; c++) {
                for (int k = 0; k < 4; k++) {
                    int nr = r + dr[k], nc = c + dc[k];
                    if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
                    if (a[r][c] < 0 || a[nr][nc] < 0 || a[nr][nc] >= a[r][c]) continue;
                    int flow = (a[r][c] - a[nr][nc]) / d;
                    change[r][c] -= flow;
                    change[nr][nc] += flow;
                }
            }
        }
        for (int r = 0; r < n; r++)
            for (int c = 0; c < m; c++)
                if (a[r][c] >= 0) a[r][c] = max(0, a[r][c] + change[r][c] - e);  // 3) 증발
    }
    int total = 0, big = 0;
    for (int r = 0; r < n; r++) {
        for (int c = 0; c < m; c++) {
            if (a[r][c] < 0) continue;
            total += a[r][c];
            big = max(big, a[r][c]);
        }
    }
    cout << total << " " << big << "\n";
    return 0;
}
