#include <algorithm>
#include <iostream>
using namespace std;

int s[101][101];  // s[r][c]: (1,1)부터 (r,c)까지의 합

int main() {
    int n, m, q;
    cin >> n >> m >> q;
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            int x;
            cin >> x;
            s[i][j] = s[i - 1][j] + s[i][j - 1] - s[i - 1][j - 1] + x;  // 겹친 부분 한 번 빼기
        }
    }
    while (q--) {
        int r1, c1, r2, c2;
        cin >> r1 >> c1 >> r2 >> c2;
        if (r1 > r2) swap(r1, r2);  // 작은 쪽이 앞에 오게
        if (c1 > c2) swap(c1, c2);
        cout << s[r2][c2] - s[r1 - 1][c2] - s[r2][c1 - 1] + s[r1 - 1][c1 - 1] << "\n";
    }
    return 0;
}
