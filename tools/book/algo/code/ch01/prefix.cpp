#include <iostream>
using namespace std;

int a[101][101], S[101][101];      // 1번부터 사용, 0번 줄은 0

int main() {
    //[build
    int n, m, q;
    cin >> n >> m >> q;
    for (int r = 1; r <= n; r++)
        for (int c = 1; c <= m; c++) {
            cin >> a[r][c];
            S[r][c] = S[r - 1][c] + S[r][c - 1]
                    - S[r - 1][c - 1] + a[r][c];
        }
    //]
    //[query
    while (q--) {
        int r1, c1, r2, c2;        // 왼쪽 위, 오른쪽 아래
        cin >> r1 >> c1 >> r2 >> c2;
        cout << S[r2][c2] - S[r1 - 1][c2]
              - S[r2][c1 - 1] + S[r1 - 1][c1 - 1] << "\n";
    }
    //]
}
