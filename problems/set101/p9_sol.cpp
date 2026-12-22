#include <algorithm>
#include <iostream>
using namespace std;

int main() {
    int n, m, q;
    int a[10][10];
    cin >> n >> m >> q;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            cin >> a[i][j];

    while (q--) {
        char cmd;
        cin >> cmd;
        int b[10][10];  // 바뀐 배열을 따로 만들어요
        int nn = n, nm = m;
        if (cmd == 'T') swap(nn, nm);
        int x = 0, k = 0;
        if (cmd == 'R' || cmd == 'C') {
            cin >> x >> k;
            x--;
        }
        for (int i = 0; i < nn; i++) {
            for (int j = 0; j < nm; j++) {
                // 새 칸 (i, j)에 올 수를 옛 배열에서 가져오기
                if (cmd == 'H') b[i][j] = a[i][m - 1 - j];
                else if (cmd == 'V') b[i][j] = a[n - 1 - i][j];
                else if (cmd == 'T') b[i][j] = a[j][i];
                else if (cmd == 'R' && i == x) b[i][j] = a[i][(j - k % m + m) % m];
                else if (cmd == 'C' && j == x) b[i][j] = a[(i - k % n + n) % n][j];
                else b[i][j] = a[i][j];
            }
        }
        n = nn;
        m = nm;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                a[i][j] = b[i][j];
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (j > 0) cout << " ";
            cout << a[i][j];
        }
        cout << "\n";
    }
    return 0;
}
