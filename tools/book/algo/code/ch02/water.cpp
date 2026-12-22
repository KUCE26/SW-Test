#include <iostream>
using namespace std;

int n, m, a[10][10];
//[eval
int dr[5] = {0, -1, 1, 0, 0};          // 0번은 제자리
int dc[5] = {0, 0, 0, -1, 1};

// p, q 번 칸에 물뿌리개를 놓았을 때 젖는 칸의 값의 합
int eval(int p, int q) {
    bool wet[10][10] = {};              // 부를 때마다 모두 false
    for (int x : {p, q})
        for (int d = 0; d < 5; d++) {
            int r = x / m + dr[d], c = x % m + dc[d];
            if (r < 0 || r >= n || c < 0 || c >= m) continue;
            wet[r][c] = true;
        }
    int sum = 0;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++)
            if (wet[r][c]) sum += a[r][c];
    return sum;
}
//]

int main() {
    cin >> n >> m;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < m; c++) cin >> a[r][c];
    //[best
    int best = 0, bp = 0, bq = 0;
    bool first = true;                  // 아직 아무것도 안 봄
    for (int p = 0; p < n * m; p++)
        for (int q = p + 1; q < n * m; q++) {
            int s = eval(p, q);
            if (first || s > best) {
                first = false;
                best = s, bp = p, bq = q;
            }
        }
    cout << best << "\n";
    cout << bp / m << " " << bp % m << " / "
         << bq / m << " " << bq % m << "\n";
    //]
}
